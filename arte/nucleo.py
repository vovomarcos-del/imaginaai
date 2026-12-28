# -*- coding: utf-8 -*-
"""Motor das cartas do imaginaAI: geometria por código, materiais, céu, luz e câmera.

Tudo é modelado aqui com numpy (nenhum modelo, foto ou textura de fora) e
renderizado no Cycles pelo módulo `bpy` (Blender). O acabamento de pintura fica
em pintura.py.
"""
import math, os, colorsys
import numpy as np
import bpy
from numba import njit, prange

R2 = math.pi / 180

# ------------------------------------------------------------------ cores
CORES = dict(
    branco='#f7f3ea', neve='#eef4fa', creme='#f3e3c2', marfim='#efe2cb', bege='#d9c19a', areia='#e2bf87',
    preto='#17141a', carvao='#2b2830', chumbo='#4a4d57', cinza='#8d929b', prata='#c4c9cf', pedra='#8f8a80',
    ouro='#e3a62f', latao='#c79a45', bronze='#8d6238', cobre='#b9693d', ferrugem='#9c4a26',
    vermelho='#c9302c', carmim='#a81d38', vinho='#5f1830', tijolo='#a3452f', coral='#ef6a54', salmao='#f29b80',
    laranja='#ea7a24', tangerina='#f2933a', ambar='#f0a93c', mostarda='#cf9a2a', amarelo='#f2c53d', limao='#dfe05a',
    oliva='#7a7a34', musgo='#5c6b32', verde='#4c8a45', mata='#23472f', esmeralda='#1f7a59', menta='#a5d9bd',
    jade='#4fa58a', turquesa='#2fa7a0', petroleo='#17505c', ciano='#58c3d6', azul='#2f66a8', ceu='#8fc1e3',
    cobalto='#1f48a0', marinho='#16264f', anil='#26306b', indigo='#30256b', violeta='#6a4bb0', roxo='#4e2a72',
    ameixa='#44203f', lilas='#b7a0dc', malva='#a77d9f', magenta='#c23a86', rosa='#e58aa6', rosinha='#f3c3cb',
    terra='#7b4a2c', barro='#a9643c', madeira='#9a6a3d', nogueira='#5a3a24', mogno='#6b2f20', palha='#dcb768',
    pele1='#f6d2b4', pele2='#e8b48c', pele3='#c98a5e', pele4='#95603f', pele5='#5f3a28',
    cab_preto='#1f1a1d', cab_cast='#4d2f1f', cab_ruivo='#b8502a', cab_loiro='#d9a94e', cab_cinza='#b9b6b2', cab_branco='#ece8e0',
    fogo='#ff9a3a', chama='#ffd27a', luar='#cfe0ff', janela='#ffc763',
)

def lin(c):
    """nome, '#hex' ou (r,g,b) sRGB 0..1 -> rgb linear"""
    if isinstance(c, np.ndarray): return c
    if isinstance(c, str):
        h = CORES.get(c, c).lstrip('#')
        c = tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    a = np.asarray(c, float)
    return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)

def ou(a, b): return b if a is None else a
def mistura(a, b, t): return lin(a) * (1 - t) + lin(b) * t
def clarear(c, t): return mistura(c, 'branco', t)
def escurecer(c, t): return lin(c) * (1 - t)
def varia(c, rnd, h=.03, s=.15, v=.15):
    r, g, b = np.clip(lin(c), 0, 1) ** (1 / 2.2)
    hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
    hh = (hh + rnd.uniform(-h, h)) % 1; ss = min(1, max(0, ss * (1 + rnd.uniform(-s, s)))); vv = min(1, max(0, vv * (1 + rnd.uniform(-v, v))))
    return np.array(colorsys.hsv_to_rgb(hh, ss, vv)) ** 2.2

# ------------------------------------------------------------------ ruído
@njit(cache=True)
def _h3(ix, iy, iz, s):
    h = (ix * 374761393 + iy * 668265263 + iz * 2147483647 + s * 1274126177) & 0xffffffff
    h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff
    return ((h ^ (h >> 16)) & 0xffffff) / 16777215.0

@njit(cache=True)
def _vn3(x, y, z, s):
    ix = math.floor(x); iy = math.floor(y); iz = math.floor(z)
    fx = x - ix; fy = y - iy; fz = z - iz
    ux = fx * fx * fx * (fx * (fx * 6 - 15) + 10); uy = fy * fy * fy * (fy * (fy * 6 - 15) + 10); uz = fz * fz * fz * (fz * (fz * 6 - 15) + 10)
    ix = int(ix); iy = int(iy); iz = int(iz)
    r = 0.0
    for k in range(2):
        for j in range(2):
            for i in range(2):
                w = (ux if i else 1 - ux) * (uy if j else 1 - uy) * (uz if k else 1 - uz)
                r += w * _h3(ix + i, iy + j, iz + k, s)
    return r * 2 - 1

@njit(cache=True, parallel=True)
def _fbm(P, oc, s, lac, gan):
    n = P.shape[0]; out = np.empty(n)
    for i in prange(n):
        a = 1.0; f = 1.0; t = 0.0; m = 0.0
        for o in range(oc):
            t += a * _vn3(P[i, 0] * f + 17.3 * o, P[i, 1] * f - 9.1 * o, P[i, 2] * f + 4.7 * o, s + o)
            m += a; a *= gan; f *= lac
        out[i] = t / m
    return out

def fbm(x, y, z=0., oc=4, s=0, lac=2.03, gan=.5):
    x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float))
    P = np.stack([x.ravel(), y.ravel(), z.ravel()], 1)
    return _fbm(P, oc, int(s), lac, gan).reshape(x.shape)

# ------------------------------------------------------------------ peças (malhas com cor por vértice, separadas por acabamento)
def _rot(ax, g):
    c, s = math.cos(g * R2), math.sin(g * R2)
    return np.array({'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax], float)

def euler(rx=0, ry=0, rz=0): return _rot('z', rz) @ _rot('y', ry) @ _rot('x', rx)

class P:
    """Peça: {acabamento: [V, F3, F4, C]}"""
    def __init__(s, d=None): s.d = d or {}
    @staticmethod
    def nova(V, F3=None, F4=None, cor='branco', ac='fosco'):
        V = np.asarray(V, float).reshape(-1, 3)
        F3 = np.asarray(F3 if F3 is not None else np.zeros((0, 3)), np.int64).reshape(-1, 3)
        F4 = np.asarray(F4 if F4 is not None else np.zeros((0, 4)), np.int64).reshape(-1, 4)
        c = lin(cor) if not (isinstance(cor, np.ndarray) and cor.ndim == 2) else cor
        C = np.broadcast_to(c, V.shape).copy()
        return P({ac: [V, F3, F4, C]})
    def copia(s): return P({k: [a.copy() for a in v] for k, v in s.d.items()})
    def __add__(s, o):
        if o is None or o == 0: return s
        d = {k: list(v) for k, v in s.d.items()}
        for k, (V, A, B, C) in o.d.items():
            if k in d:
                v = d[k]; n = len(v[0])
                d[k] = [np.concatenate([v[0], V]), np.concatenate([v[1], A + n]), np.concatenate([v[2], B + n]), np.concatenate([v[3], C])]
            else: d[k] = [V, A, B, C]
        return P(d)
    __radd__ = __add__
    def V(s): return np.concatenate([v[0] for v in s.d.values()])
    def deforma(s, fn):
        for v in s.d.values(): v[0] = fn(v[0].copy())
        return s
    def pinta(s, fn):
        """fn(V, C) -> C"""
        for v in s.d.values(): v[3] = fn(v[0], v[3].copy())
        return s
    def mv(s, x=0, y=0, z=0):
        if not np.isscalar(x): x, y, z = x
        for v in s.d.values(): v[0] = v[0] + np.array([x, y, z], float)
        return s
    def mat(s, M):
        fl = np.linalg.det(M) < 0
        for v in s.d.values():
            v[0] = v[0] @ np.asarray(M).T
            if fl: v[1] = v[1][:, ::-1]; v[2] = v[2][:, ::-1]
        return s
    def rx(s, g): return s.mat(_rot('x', g))
    def ry(s, g): return s.mat(_rot('y', g))
    def rz(s, g): return s.mat(_rot('z', g))
    def esc(s, x, y=None, z=None):
        if y is None: y = z = x
        return s.mat(np.diag([x, y, z]).astype(float))
    def ac(s, nome):
        """troca o acabamento de tudo"""
        r = P()
        for v in s.d.values(): r = r + P({nome: v})
        return r
    def limites(s): V = s.V(); return V.min(0), V.max(0)
    def nv(s): return sum(len(v[0]) for v in s.d.values())
    def poe(s, x=0, y=0, z=0, e=1., rz=0, rx=0, ry=0, nome='p'):
        """coloca na cena"""
        if not np.isscalar(x): x, y, z = x
        q = s.copia()
        if e != 1.: q.esc(e) if np.isscalar(e) else q.esc(*e)
        if rx: q.rx(rx)
        if ry: q.ry(ry)
        if rz: q.rz(rz)
        q.mv(x, y, z)
        for ac, v in q.d.items(): _objeto(v, ac, nome)
        return q

def soma(l):
    """junta muitas peças de uma vez (mais rápido que somar uma a uma)"""
    d = {}
    for p in l:
        if p is None: continue
        for k, v in p.d.items(): d.setdefault(k, []).append(v)
    out = {}
    for k, vs in d.items():
        off = np.cumsum([0] + [len(v[0]) for v in vs])[:-1]
        out[k] = [np.concatenate([v[0] for v in vs]), np.concatenate([v[1] + o for v, o in zip(vs, off)]),
                  np.concatenate([v[2] + o for v, o in zip(vs, off)]), np.concatenate([v[3] for v in vs])]
    return P(out)

def replica(p, T, tint=0., rnd=None):
    """T: lista de (x,y,z,escala,rz[,rx,ry]) — copia a peça em cada lugar, numa malha só"""
    T = np.asarray(T, float)
    if len(T) == 0: return P()
    if T.shape[1] < 7: T = np.concatenate([T, np.zeros((len(T), 7 - T.shape[1]))], 1)
    n = len(T); rnd = rnd or np.random.RandomState(1)
    a, b, c = T[:, 4] * R2, T[:, 5] * R2, T[:, 6] * R2
    z0 = np.zeros(n); o = np.ones(n)
    Rz = np.stack([np.cos(a), -np.sin(a), z0, np.sin(a), np.cos(a), z0, z0, z0, o], 1).reshape(n, 3, 3)
    Rx = np.stack([o, z0, z0, z0, np.cos(b), -np.sin(b), z0, np.sin(b), np.cos(b)], 1).reshape(n, 3, 3)
    Ry = np.stack([np.cos(c), z0, np.sin(c), z0, o, z0, -np.sin(c), z0, np.cos(c)], 1).reshape(n, 3, 3)
    M = Rz @ Ry @ Rx * T[:, 3][:, None, None]
    tt = 1 + (rnd.rand(n, 1, 3) * .35 + rnd.rand(n, 1, 1) * .65 - .5) * 2 * tint
    out = {}
    for ac, (V, A, B, C) in p.d.items():
        nv = len(V); of = (np.arange(n) * nv)[:, None, None]
        VV = np.einsum('nij,vj->nvi', M, V) + T[:, None, :3]
        out[ac] = [VV.reshape(-1, 3), (A[None] + of).reshape(-1, 3), (B[None] + of).reshape(-1, 4), (np.clip(C[None] * tt, 0, 1.)).reshape(-1, 3)]
    return P(out)

# ------------------------------------------------------------------ formas básicas
def esfera(r=1., cor='branco', ac='fosco', n=28, m=None):
    m = m or n // 2
    rr = (r, r, r) if np.isscalar(r) else r
    th = np.linspace(0, math.pi, m + 1)[1:-1]; ph = np.arange(n) / n * 2 * math.pi
    V = [[0, 0, 1]] + [[math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)] for t in th for p in ph] + [[0, 0, -1]]
    F3 = [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)]; k = len(V) - 1; b = 1 + (m - 2) * n
    F3 += [[k, b + (i + 1) % n, b + i] for i in range(n)]
    F4 = [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n] for j in range(m - 2) for i in range(n)]
    return P.nova(np.array(V) * np.array(rr), F3, F4, cor, ac)

def caixa(x, y, z, cor='branco', ac='fosco', b=None, seg=3):
    """caixa com cantos arredondados, centrada em x,y e apoiada em z=0"""
    if b is None: b = min(x, y, z) * .06
    b = min(b, x / 2 - 1e-5, y / 2 - 1e-5, z / 2 - 1e-5)
    k = seg * 4
    ph = np.concatenate([np.linspace(0, 90, seg + 1) + q for q in (0, 90, 180, 270)]) * R2
    sx = np.concatenate([np.full(seg + 1, a) for a in (1, -1, -1, 1)]); sy = np.concatenate([np.full(seg + 1, a) for a in (1, 1, -1, -1)])
    th = np.concatenate([np.linspace(-90, 0, seg + 1), np.linspace(0, 90, seg + 1)]) * R2
    sz = np.concatenate([np.full(seg + 1, -1), np.full(seg + 1, 1)])
    n = len(ph); V = []
    for t, s in zip(th, sz):
        V.append(np.stack([sx * (x / 2 - b) + b * np.cos(t) * np.cos(ph), sy * (y / 2 - b) + b * np.cos(t) * np.sin(ph), np.full(n, s * (z / 2 - b) + b * math.sin(t) + z / 2)], 1))
    V = np.concatenate(V); m = len(th)
    F4 = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)]
    # tampas planas: os 4 cantos
    c0 = [0, seg + 1, 2 * (seg + 1), 3 * (seg + 1)]
    F4.append([c0[3], c0[2], c0[1], c0[0]]); t0 = (m - 1) * n; F4.append([t0 + c for c in c0])
    return P.nova(V, None, F4, cor, ac)

def _quinas(pf, ang=38):
    """divide um perfil em trechos lisos nas quinas"""
    pf = [np.array(p, float) for p in pf]; ts = [[pf[0]]]
    for i in range(1, len(pf)):
        ts[-1].append(pf[i])
        if i < len(pf) - 1:
            a = pf[i] - pf[i - 1]; b = pf[i + 1] - pf[i]; na, nb = np.linalg.norm(a), np.linalg.norm(b)
            if na > 1e-9 and nb > 1e-9 and np.dot(a, b) / na / nb < math.cos(ang * R2): ts.append([pf[i]])
    return ts

def torno(perfil, cor='branco', ac='fosco', n=40, ang=38, arco=360):
    """sólido de revolução; perfil = [(raio, z), ...] de baixo para cima"""
    r = P(); fecha = arco >= 360
    ph = np.arange(n if fecha else n + 1) / n * arco * R2; k = len(ph)
    for tr in _quinas(perfil, ang):
        tr = np.array(tr); V = np.stack([np.outer(tr[:, 0], np.cos(ph)), np.outer(tr[:, 0], np.sin(ph)), np.repeat(tr[:, 1][:, None], k, 1)], 2).reshape(-1, 3)
        m = len(tr); F = [[j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i] for j in range(m - 1) for i in range(k if fecha else k - 1)]
        r = r + P.nova(V, None, F, cor, ac)
    return r

def cil(r1, r2, h, cor='branco', ac='fosco', n=32, b=0.):
    """cilindro/cone com tampas, apoiado em z=0; b = chanfro"""
    if b: pf = [(0, 0), (r1 - b, 0), (r1 - b * .3, b * .3), (r1, b), (r2, h - b), (r2 - b * .3, h - b * .3), (r2 - b, h), (0, h)]
    else: pf = [(0, 0), (r1, 0), (r2, h), (0, h)]
    return torno([(max(a, 0), z) for a, z in pf], cor, ac, n)

def toro(R, r, cor='branco', ac='fosco', n=48, m=14, arco=360):
    fe = arco >= 360; u = np.arange(n if fe else n + 1) / n * arco * R2; v = np.arange(m) / m * 2 * math.pi; k = len(u)
    V = np.array([[(R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)] for a in u for b in v])
    F = [[i * m + j, ((i + 1) % k) * m + j, ((i + 1) % k) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(k if fe else k - 1) for j in range(m)]
    return P.nova(V, None, F, cor, ac)

def curva(pts, k=8, fecha=False):
    """Catmull-Rom"""
    p = np.asarray(pts, float); n = len(p)
    if n < 3 and not fecha: return np.linspace(p[0], p[-1], max(2, k))
    ex = np.concatenate([p[-1:], p, p[:2]]) if fecha else np.concatenate([[2 * p[0] - p[1]], p, [2 * p[-1] - p[-2]]])
    out = []; t = np.arange(k) / k
    for i in range(1, len(ex) - 2):
        a, b, c, d = ex[i - 1], ex[i], ex[i + 1], ex[i + 2]
        for u in t: out.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    if not fecha: out.append(p[-1])
    return np.array(out)

def tubo(pts, r=.05, cor='branco', ac='fosco', n=10, fecha=False, liso=0, chato=1., ponta=True):
    """tubo ao longo de uma linha; r número, lista ou função(t)"""
    p = np.asarray(pts, float)
    if p.shape[1] == 2: p = np.concatenate([p, np.zeros((len(p), 1))], 1)
    if liso:
        m0 = len(p); p = curva(p, liso, fecha)
        if not np.isscalar(r) and not callable(r): r = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(r)), r)
    m = len(p)
    rr = np.full(m, r, float) if np.isscalar(r) else np.array([r(t) for t in np.linspace(0, 1, m)]) if callable(r) else np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(r)), r)
    T = np.gradient(p, axis=0) if not fecha else np.roll(p, -1, 0) - np.roll(p, 1, 0)
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12
    u = np.cross(T[0], [0, 0, 1.]);
    if np.linalg.norm(u) < 1e-3: u = np.cross(T[0], [0, 1., 0])
    u /= np.linalg.norm(u); U = [u]
    for i in range(1, m):
        w = U[-1] - T[i] * np.dot(U[-1], T[i]); U.append(w / (np.linalg.norm(w) + 1e-12))
    U = np.array(U); W = np.cross(T, U); a = np.arange(n) / n * 2 * math.pi
    V = (p[:, None] + rr[:, None, None] * (U[:, None] * np.cos(a)[None, :, None] + W[:, None] * np.sin(a)[None, :, None] * chato)).reshape(-1, 3)
    F = [[i * n + j, i * n + (j + 1) % n, ((i + 1) % m) * n + (j + 1) % n, ((i + 1) % m) * n + j] for i in range(m if fecha else m - 1) for j in range(n)]
    F3 = []
    if not fecha:
        k = len(V); e = rr[0] * .6 if ponta else 0; e2 = rr[-1] * .6 if ponta else 0
        V = np.concatenate([V, [p[0] - T[0] * e, p[-1] + T[-1] * e2]])
        F3 = [[k, (j + 1) % n, j] for j in range(n)] + [[k + 1, (m - 1) * n + j, (m - 1) * n + (j + 1) % n] for j in range(n)]
    return P.nova(V, F3, F, cor, ac)

def grade(X, Y, Z, cor='branco', ac='fosco', dupla=False):
    """superfície a partir de três matrizes (m,n)"""
    m, n = X.shape; V = np.stack([X, Y, Z], 2).reshape(-1, 3); i, j = np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')
    a = (i * n + j).ravel(); F = np.stack([a, a + n, a + n + 1, a + 1], 1)
    C = cor.reshape(-1, 3) if isinstance(cor, np.ndarray) and cor.ndim == 3 else cor
    return P.nova(V, None, F, C, ac)

def chapa(contorno, h=.1, cor='branco', ac='fosco', b=.0, furos=(), seg=2):
    """polígono 2D (x,y) extrudado em z (0..h), com chanfro arredondado b"""
    import mapbox_earcut as ec
    aneis = [np.asarray(contorno, float)[:, :2]] + [np.asarray(f, float)[:, :2] for f in furos]
    def area(a): x, y = a[:, 0], a[:, 1]; return .5 * np.sum(x * np.roll(y, -1) - y * np.roll(x, -1))
    aneis = [a if (area(a) > 0) == (i == 0) else a[::-1] for i, a in enumerate(aneis)]
    def recua(a, d):
        if d <= 0: return a
        e = np.roll(a, -1, 0) - a; e /= np.linalg.norm(e, axis=1)[:, None] + 1e-12
        n1 = np.stack([-e[:, 1], e[:, 0]], 1); n0 = np.roll(n1, 1, 0); s = n0 + n1; q = np.sum(s * s, 1)
        s = s / np.maximum(q, .35)[:, None] * 2
        return a + s * d
    r = P()
    b = min(b, h * .49)
    ang = np.linspace(0, 90, seg + 1) * R2 if b > 0 else np.array([90 * R2])
    niv = [(b * (1 - math.sin(t)), b * (1 - math.cos(t))) for t in ang]          # (recuo, z)
    lados = niv + [(d, h - z) for d, z in niv[::-1]] if b > 0 else [(0, 0), (0, h)]
    for a in aneis:
        k = len(a); L = [np.concatenate([recua(a, d), np.full((k, 1), z)], 1) for d, z in lados]
        # quinas vivas no contorno
        e = np.roll(a, -1, 0) - a; e /= np.linalg.norm(e, axis=1)[:, None] + 1e-12; viva = np.sum(e * np.roll(e, 1, 0), 1) < math.cos(35 * R2)
        V = np.concatenate(L); m = len(L); ex = {}
        VV = [V]; nv = len(V)
        for i in np.where(viva)[0]:
            ex[i] = nv; VV.append(V[np.arange(m) * k + i]); nv += m
        F = []
        for i in range(k):
            i2 = (i + 1) % k
            for j in range(m - 1):
                p0 = ex[i] + j if i in ex else j * k + i; p1 = ex[i] + j + 1 if i in ex else (j + 1) * k + i
                F.append([p0, j * k + i2, (j + 1) * k + i2, p1])
        r = r + P.nova(np.concatenate(VV), None, F, cor, ac)
    top = [recua(a, b) for a in aneis]; T = np.concatenate(top); idx = np.cumsum([len(a) for a in top]).astype(np.uint32)
    tri = ec.triangulate_float64(T, idx).reshape(-1, 3).astype(np.int64)
    s = T[tri]; cr = (s[:, 1, 0] - s[:, 0, 0]) * (s[:, 2, 1] - s[:, 0, 1]) - (s[:, 1, 1] - s[:, 0, 1]) * (s[:, 2, 0] - s[:, 0, 0]); tri[cr < 0] = tri[cr < 0][:, ::-1]
    r = r + P.nova(np.concatenate([T, np.full((len(T), 1), h)], 1), tri, None, cor, ac)
    r = r + P.nova(np.concatenate([T, np.zeros((len(T), 1))], 1), tri[:, ::-1], None, cor, ac)
    return r

def circ(r, n=48, x=0, y=0, ry=None): a = np.arange(n) / n * 2 * math.pi; return np.stack([x + r * np.cos(a), y + (ry or r) * np.sin(a)], 1)
def estrela2d(R, r, n=5, g=90): a = (np.arange(2 * n) * 180 / n + g) * R2; q = np.where(np.arange(2 * n) % 2 == 0, R, r); return np.stack([q * np.cos(a), q * np.sin(a)], 1)

# ------------------------------------------------------------------ corpos orgânicos (campo de distância + marching cubes)
# cada parte: (tipo, dados, cor, k)  — k = quanto se funde com o que veio antes
@njit(cache=True)
def _dist(tp, q, x, y, z):
    if tp == 0:  # elipsoide: inv(9) centro(3) raios(3)
        a = x - q[9]; b = y - q[10]; c = z - q[11]
        X = (q[0] * a + q[1] * b + q[2] * c) / q[12]; Y = (q[3] * a + q[4] * b + q[5] * c) / q[13]; Z = (q[6] * a + q[7] * b + q[8] * c) / q[14]
        k0 = math.sqrt(X * X + Y * Y + Z * Z)
        k1 = math.sqrt((X / q[12]) ** 2 + (Y / q[13]) ** 2 + (Z / q[14]) ** 2)
        if k1 < 1e-9: return -min(q[12], q[13], q[14])
        return k0 * (k0 - 1) / k1
    if tp == 1:  # cone redondo a(3) b(3) ra rb
        ax, ay, az, bx, by, bz, ra, rb = q[0], q[1], q[2], q[3], q[4], q[5], q[6], q[7]
        dx = bx - ax; dy = by - ay; dz = bz - az; px = x - ax; py = y - ay; pz = z - az
        l2 = dx * dx + dy * dy + dz * dz
        t = 0.0 if l2 < 1e-12 else min(1.0, max(0.0, (px * dx + py * dy + pz * dz) / l2))
        return math.sqrt((px - dx * t) ** 2 + (py - dy * t) ** 2 + (pz - dz * t) ** 2) - (ra + (rb - ra) * t)
    if tp == 2:  # caixa redonda: inv(9) centro(3) meia(3) r
        a = x - q[9]; b = y - q[10]; c = z - q[11]
        X = abs(q[0] * a + q[1] * b + q[2] * c) - q[12] + q[15]; Y = abs(q[3] * a + q[4] * b + q[5] * c) - q[13] + q[15]; Z = abs(q[6] * a + q[7] * b + q[8] * c) - q[14] + q[15]
        return math.sqrt(max(X, 0.) ** 2 + max(Y, 0.) ** 2 + max(Z, 0.) ** 2) + min(max(X, max(Y, Z)), 0.) - q[15]
    if tp == 3:  # toro: inv(9) centro(3) R r
        a = x - q[9]; b = y - q[10]; c = z - q[11]
        X = q[0] * a + q[1] * b + q[2] * c; Y = q[3] * a + q[4] * b + q[5] * c; Z = q[6] * a + q[7] * b + q[8] * c
        return math.sqrt((math.sqrt(X * X + Y * Y) - q[12]) ** 2 + Z * Z) - q[13]
    if tp == 4:  # meio-espaço: normal(3) d  (dentro onde n.p < d)
        return q[0] * x + q[1] * y + q[2] * z - q[3]
    return 1e9

@njit(cache=True, parallel=True)
def _campo(xs, ys, zs, TP, OP, K, Q):
    nx, ny, nz = len(xs), len(ys), len(zs); D = np.empty((nx, ny, nz), np.float32); m = len(TP)
    for i in prange(nx):
        for j in range(ny):
            for l in range(nz):
                d = 1e3
                for p in range(m):
                    if OP[p] == 3: continue
                    e = _dist(TP[p], Q[p], xs[i], ys[j], zs[l]); k = max(K[p], 1e-6)
                    if OP[p] == 0:
                        h = max(k - abs(d - e), 0.) / k; d = min(d, e) - h * h * k * .25
                    elif OP[p] == 1:
                        h = max(k - abs(d + e), 0.) / k; d = max(d, -e) + h * h * k * .25
                    else:
                        h = max(k - abs(d - e), 0.) / k; d = max(d, e) + h * h * k * .25
                D[i, j, l] = d
    return D

@njit(cache=True, parallel=True)
def _corv(V, TP, OP, K, Q, CO, suave):
    n = len(V); C = np.empty((n, 3)); m = len(TP)
    for i in prange(n):
        d = 1e3; r = 0.; g = 0.; b = 0.
        for p in range(m):
            e = _dist(TP[p], Q[p], V[i, 0], V[i, 1], V[i, 2])
            if OP[p] == 1: d = max(d, -e); continue
            if OP[p] == 2: d = max(d, e); continue
            if OP[p] == 3:
                w = min(1., max(0., .5 - e / max(K[p], 1e-6)))
            else:
                s = max(suave, K[p] * .12); w = min(1., max(0., .5 + .5 * (d - e) / s)); d = min(d, e)
            w = w * w * (3 - 2 * w)
            r += (CO[p, 0] - r) * w; g += (CO[p, 1] - g) * w; b += (CO[p, 2] - b) * w
        C[i, 0] = r; C[i, 1] = g; C[i, 2] = b
    return C

def el(c, r, cor='branco', k=.0, rot=(0, 0, 0), op=0):
    M = euler(*rot).T; rr = (r, r, r) if np.isscalar(r) else r
    return (0, op, k, lin(cor), list(M.ravel()) + list(c) + list(rr), np.array([np.array(c) - max(rr), np.array(c) + max(rr)]))
def cp(a, b, ra, rb=None, cor='branco', k=.0, op=0):
    rb = ra if rb is None else rb; m = max(ra, rb)
    return (1, op, k, lin(cor), list(a) + list(b) + [ra, rb], np.array([np.minimum(a, b) - m, np.maximum(a, b) + m]))
def bx(c, h, cor='branco', k=.0, r=.0, rot=(0, 0, 0), op=0):
    M = euler(*rot).T; m = np.linalg.norm(h)
    return (2, op, k, lin(cor), list(M.ravel()) + list(c) + list(h) + [r], np.array([np.array(c) - m, np.array(c) + m]))
def tr(c, R, r, cor='branco', k=.0, rot=(0, 0, 0), op=0):
    M = euler(*rot).T; m = R + r
    return (3, op, k, lin(cor), list(M.ravel()) + list(c) + [R, r], np.array([np.array(c) - m, np.array(c) + m]))
def corda(pts, rs, cor='branco', k=.0, ki=None):
    """sequência de cones redondos ao longo de pontos"""
    rs = np.interp(np.linspace(0, 1, len(pts)), np.linspace(0, 1, len(np.atleast_1d(rs))), np.atleast_1d(rs)); ki = k if ki is None else ki
    return [cp(pts[i], pts[i + 1], rs[i], rs[i + 1], cor, k if i == 0 else ki) for i in range(len(pts) - 1)]
def _op(p, op): return (p[0], op) + tuple(p[2:])
def menos(p): return _op(p, 1)
def corta(p): return _op(p, 2)
def tinta(p): return _op(p, 3)
def plano_corte(n, d, k=0.): return (4, 2, k, lin('branco'), list(n) + [d], None)

def corpo(partes, res=.02, ac='fosco', suave=.006, lim=None):
    """funde as partes numa malha só. `partes` pode ter listas dentro."""
    from skimage.measure import marching_cubes
    L = []
    def abre(x):
        for a in x:
            if isinstance(a, list): abre(a)
            elif a is not None: L.append(a)
    abre(partes)
    TP = np.array([a[0] for a in L], np.int64); OP = np.array([a[1] for a in L], np.int64); K = np.array([a[2] for a in L], float)
    CO = np.array([a[3] for a in L], float); Q = np.zeros((len(L), 18))
    for i, a in enumerate(L): Q[i, :len(a[4])] = a[4]
    bb = [a[5] for a in L if a[1] == 0 and a[5] is not None]
    lo = np.min([b[0] for b in bb], 0) - res * 3; hi = np.max([b[1] for b in bb], 0) + res * 3
    if lim is not None: lo = np.maximum(lo, lim[0]); hi = np.minimum(hi, lim[1])
    nn = np.ceil((hi - lo) / res).astype(int) + 1
    while np.prod(nn.astype(float)) > 9e6: res *= 1.2; nn = np.ceil((hi - lo) / res).astype(int) + 1
    ax = [lo[i] + np.arange(nn[i]) * res for i in range(3)]
    D = _campo(ax[0], ax[1], ax[2], TP, OP, K, Q)
    V, F, _, _ = marching_cubes(D, 0., spacing=(res, res, res)); V = V + lo
    C = _corv(V, TP, OP, K, Q, CO, suave)
    return P.nova(V, F[:, ::-1], None, C, ac)

# ------------------------------------------------------------------ materiais
_MATS = {}
def _nt(nt, tipo, **kw):
    n = nt.nodes.new(tipo)
    for k, v in kw.items():
        if k.startswith('_'): setattr(n, k[1:], v)
    return n
def _lig(nt, a, b): nt.links.new(a, b)

ACAB = dict(
    fosco=dict(rug=.85, var=.16, esp=.25), cetim=dict(rug=.42, var=.10, esp=.5), polido=dict(rug=.16, var=.06, esp=.6, verniz=.5),
    metal=dict(rug=.28, var=.12, metal=1.), metalv=dict(rug=.45, var=.35, metal=.9), pano=dict(rug=.9, var=.18, esp=.1, veludo=.5),
    pelo=dict(rug=.95, var=.22, esp=.1, veludo=.35, esc=9.), pedra=dict(rug=.95, var=.38, esp=.15, esc=2.2, rel=.35), casca=dict(rug=.95, var=.45, esp=.1, esc=6., rel=.5),
    madeira=dict(rug=.7, var=.3, esp=.3, veio=1), cera=dict(rug=.45, var=.05, esp=.4, sss=.35), folha=dict(rug=.65, var=.25, esp=.25, transl=.35, esc=1.6),
    nuvem=dict(rug=1., var=.03, esp=0., sss=.0, transl=.25, esc=.7), neve=dict(rug=.8, var=.05, esp=.2, sss=.15, esc=.8), pele=dict(rug=.6, var=.05, esp=.3, sss=.12),
    terra=dict(rug=1., var=.3, esp=.05, esc=1.1), papel=dict(rug=.9, var=.05, esp=.15, transl=.18), osso=dict(rug=.5, var=.1, esp=.4),
    lua_=dict(rug=1., var=.22, esp=.0, esc=2.6, brilha=.75), aceso=dict(rug=.7, var=.06, esp=.2, brilha=.5), grama=dict(rug=.95, var=.35, esp=.08, esc=2.4, transl=.2),
    luz=dict(emis=4.), luzf=dict(emis=1.3), luzF=dict(emis=14.), sombra=dict(rug=1., var=.0, esp=0.),
)

def material(ac):
    if ac in _MATS:
        try: _MATS[ac].name; return _MATS[ac]
        except ReferenceError: pass
    m = bpy.data.materials.new(ac); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = _nt(nt, 'ShaderNodeOutputMaterial'); col = _nt(nt, 'ShaderNodeVertexColor'); col.layer_name = 'Cor'
    if ac.startswith('vidro'):
        g = _nt(nt, 'ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value = 1.32; g.inputs['Roughness'].default_value = .02 if ac == 'vidro' else .25
        t = _nt(nt, 'ShaderNodeBsdfTransparent'); mx = _nt(nt, 'ShaderNodeMixShader'); lp = _nt(nt, 'ShaderNodeLightPath')
        mt = _nt(nt, 'ShaderNodeMath', _operation='MAXIMUM'); _lig(nt, lp.outputs['Is Shadow Ray'], mt.inputs[0]); _lig(nt, lp.outputs['Is Diffuse Ray'], mt.inputs[1])
        fr = _nt(nt, 'ShaderNodeMixShader'); fr.inputs[0].default_value = .45; tt = _nt(nt, 'ShaderNodeBsdfTransparent')
        _lig(nt, col.outputs[0], g.inputs[0]); _lig(nt, col.outputs[0], t.inputs[0]); _lig(nt, col.outputs[0], tt.inputs[0])
        _lig(nt, tt.outputs[0], fr.inputs[1]); _lig(nt, g.outputs[0], fr.inputs[2])
        _lig(nt, mt.outputs[0], mx.inputs[0]); _lig(nt, fr.outputs[0], mx.inputs[1]); _lig(nt, t.outputs[0], mx.inputs[2]); _lig(nt, mx.outputs[0], out.inputs[0])
        _MATS[ac] = m; return m
    if ac.startswith('luz'):
        e = _nt(nt, 'ShaderNodeEmission'); e.inputs[1].default_value = ACAB[ac]['emis']; _lig(nt, col.outputs[0], e.inputs[0]); _lig(nt, e.outputs[0], out.inputs[0]); _MATS[ac] = m; return m
    if ac in ('geleia', 'espelho_'):
        if ac == 'espelho_':
            g = _nt(nt, 'ShaderNodeBsdfAnisotropic'); g.inputs['Roughness'].default_value = .02; _lig(nt, col.outputs[0], g.inputs[0]); _lig(nt, g.outputs[0], out.inputs[0]); _MATS[ac] = m; return m
        t = _nt(nt, 'ShaderNodeBsdfTransparent'); tl = _nt(nt, 'ShaderNodeBsdfTranslucent'); e = _nt(nt, 'ShaderNodeEmission'); e.inputs[1].default_value = .55; ad = _nt(nt, 'ShaderNodeAddShader'); mx = _nt(nt, 'ShaderNodeMixShader')
        lw = _nt(nt, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mr = _nt(nt, 'ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .30; mr.inputs['To Max'].default_value = .95; _lig(nt, lw.outputs[1], mr.inputs['Value'])
        for q in (tl, e): _lig(nt, col.outputs[0], q.inputs[0])
        _lig(nt, tl.outputs[0], ad.inputs[0]); _lig(nt, e.outputs[0], ad.inputs[1]); _lig(nt, mr.outputs[0], mx.inputs[0]); _lig(nt, t.outputs[0], mx.inputs[1]); _lig(nt, ad.outputs[0], mx.inputs[2]); _lig(nt, mx.outputs[0], out.inputs[0]); _MATS[ac] = m; return m
    if ac == 'veu':  # luz translúcida aditiva (fachos, auras)
        e = _nt(nt, 'ShaderNodeEmission'); e.inputs[1].default_value = 1.; t = _nt(nt, 'ShaderNodeBsdfTransparent'); ad = _nt(nt, 'ShaderNodeAddShader')
        _lig(nt, col.outputs[0], e.inputs[0]); _lig(nt, e.outputs[0], ad.inputs[0]); _lig(nt, t.outputs[0], ad.inputs[1]); _lig(nt, ad.outputs[0], out.inputs[0]); _MATS[ac] = m; return m
    if ac.startswith('mar'):
        a = dict(mar=(.09, 1.1, .16), marcalmo=(.03, .55, .06), marbravo=(.12, .8, .5), marespelho=(.012, .4, .02)).get(ac, (.09, 1.1, .16))
        b = _nt(nt, 'ShaderNodeBsdfPrincipled'); _lig(nt, col.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = a[0]; b.inputs['Specular IOR Level'].default_value = .9
        ge = _nt(nt, 'ShaderNodeNewGeometry'); mp = _nt(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.5, 1); n1 = _nt(nt, 'ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = a[1]; n1.inputs['Detail'].default_value = 4.
        bu = _nt(nt, 'ShaderNodeBump'); bu.inputs['Strength'].default_value = 1.; bu.inputs['Distance'].default_value = a[2]
        _lig(nt, ge.outputs['Position'], mp.inputs[0]); _lig(nt, mp.outputs[0], n1.inputs['Vector']); _lig(nt, n1.outputs[0], bu.inputs['Height']); _lig(nt, bu.outputs[0], b.inputs['Normal']); _lig(nt, b.outputs[0], out.inputs[0])
        _MATS[ac] = m; return m
    a = dict(rug=.8, var=.12, esp=.3, metal=0., verniz=0., veludo=0., sss=0., transl=0., esc=3.5, rel=0., veio=0); a.update(ACAB[ac])
    b = _nt(nt, 'ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = a['rug']; b.inputs['Metallic'].default_value = a['metal']; b.inputs['Specular IOR Level'].default_value = a['esp']
    b.inputs['Coat Weight'].default_value = a['verniz']; b.inputs['Coat Roughness'].default_value = .08; b.inputs['Sheen Weight'].default_value = a['veludo']
    if a['sss']: b.inputs['Subsurface Weight'].default_value = a['sss']; b.inputs['Subsurface Radius'].default_value = (.25, .12, .07); b.inputs['Subsurface Scale'].default_value = .5
    cor = col.outputs[0]
    ge = _nt(nt, 'ShaderNodeNewGeometry'); vec = ge.outputs['Position']
    if a['veio']:
        mp = _nt(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (6, 6, .7); _lig(nt, vec, mp.inputs[0]); vec = mp.outputs[0]
    if a['var']:
        n1 = _nt(nt, 'ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = a['esc']; n1.inputs['Detail'].default_value = 3.; n1.inputs['Roughness'].default_value = .6; _lig(nt, vec, n1.inputs['Vector'])
        mr = _nt(nt, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .28; mr.inputs['From Max'].default_value = .72; mr.inputs['To Min'].default_value = 1 - a['var'] * 1.3; mr.inputs['To Max'].default_value = 1 + a['var']; _lig(nt, n1.outputs[0], mr.inputs['Value'])
        hs = _nt(nt, 'ShaderNodeVectorMath', _operation='SCALE'); _lig(nt, cor, hs.inputs[0]); _lig(nt, mr.outputs[0], hs.inputs['Scale']); cor = hs.outputs[0]
        if a['rel']:
            bu = _nt(nt, 'ShaderNodeBump'); bu.inputs['Strength'].default_value = a['rel']; bu.inputs['Distance'].default_value = .12; _lig(nt, n1.outputs[0], bu.inputs['Height']); _lig(nt, bu.outputs[0], b.inputs['Normal'])
    _lig(nt, cor, b.inputs['Base Color']); fim = b.outputs[0]
    if a.get('brilha'): _lig(nt, cor, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = a['brilha']
    if a['transl']:
        tl = _nt(nt, 'ShaderNodeBsdfTranslucent'); _lig(nt, cor, tl.inputs[0]); mx = _nt(nt, 'ShaderNodeMixShader'); mx.inputs[0].default_value = a['transl']; _lig(nt, fim, mx.inputs[1]); _lig(nt, tl.outputs[0], mx.inputs[2]); fim = mx.outputs[0]
    _lig(nt, fim, out.inputs[0]); _MATS[ac] = m; return m

NO_ESPELHO = [True]  # False: o que for posto daqui em diante não aparece refletido na água nem no espelho
def _objeto(v, ac, nome):
    V, A, B, C = v
    if len(V) == 0: return None
    me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    nl = A.size + B.size; me.loops.add(nl); me.loops.foreach_set('vertex_index', np.concatenate([A.ravel(), B.ravel()]).astype(np.int32))
    nf = len(A) + len(B); me.polygons.add(nf)
    me.polygons.foreach_set('loop_start', np.concatenate([np.arange(len(A)) * 3, A.size + np.arange(len(B)) * 4]).astype(np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(nf, bool))
    ca = me.color_attributes.new('Cor', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([np.clip(C, 0, None), np.ones((len(C), 1))], 1).astype(np.float32).ravel())
    me.update(calc_edges=True); me.materials.append(material(ac))
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
    if ac in ('veu',): o.visible_shadow = False
    if not NO_ESPELHO[0]: o.visible_glossy = False
    return o

# ------------------------------------------------------------------ cena
class Cena:
    def __init__(c, n=0, larg=640, alt=960):
        bpy.ops.wm.read_factory_settings(use_empty=True); _MATS.clear()
        c.n = n; c.W, c.H = larg, alt; c.rnd = np.random.RandomState(1000 + n); c.s = bpy.context.scene
        c.pos = dict(exp=1., contraste=1.0, sat=1.0, brilho=.5, limiar=1.0, vinheta=.35, nevoa=None, quente=None, frio=None, traco=1., raios=None, detalhe=1.)
        s = c.s; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.render.resolution_x = larg; s.render.resolution_y = alt; s.render.resolution_percentage = 100
        cy = s.cycles; cy.samples = 40; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
        cy.max_bounces = 5; cy.diffuse_bounces = 2; cy.glossy_bounces = 3; cy.transmission_bounces = 5; cy.transparent_max_bounces = 12; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.sample_clamp_indirect = 4.
        s.render.threads_mode = 'AUTO'; s.view_settings.view_transform = 'Raw'
        vl = s.view_layers[0]; vl.use_pass_mist = True; vl.use_pass_normal = True; vl.use_pass_z = True
        c.w = bpy.data.worlds.new('ceu'); s.world = c.w; c.w.use_nodes = True
        c.camera()

    # câmera: de -> para; graus de abertura vertical
    def camera(c, de=(0, -10, 1.6), para=(0, 0, 2.2), fov=48, rolo=0, foco=None, f=2.8):
        cam = c.s.camera
        if cam is None:
            cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); c.s.collection.objects.link(cam); c.s.camera = cam
        from mathutils import Vector, Quaternion
        d = Vector(para) - Vector(de); q = d.to_track_quat('-Z', 'Y')
        if rolo: q = q @ Quaternion((0, 0, 1), rolo * R2)
        cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = q; cam.location = de
        cd = cam.data; cd.sensor_fit = 'VERTICAL'; cd.angle = fov * R2; cd.clip_end = 5000; cd.clip_start = .02
        cd.dof.use_dof = foco is not None
        if foco is not None: cd.dof.focus_distance = foco; cd.dof.aperture_fstop = f
        c.cde = np.array(de, float); c.cpara = np.array(para, float)

    def ceu(c, cores, sol=None, scor='#fff2d0', stam=2.2, halo=1., nuvens=0., ncor=('#ffffff', '#c9b8c8'), nesc=1., estrelas=0., forca=1., dens=.5, topo=.6, chao=None, semente=None, esfera_=False):
        """cores: [(altura 0..1, cor)], sol=(azimute, elevação) em graus; azimute 0 = para onde a câmera olha (+y)"""
        nt = c.w.node_tree; nt.nodes.clear(); N = lambda t, **k: _nt(nt, t, **k); L = lambda a, b: _lig(nt, a, b)
        sem = c.n * 7.31 if semente is None else semente
        tc = N('ShaderNodeTexCoord'); d = tc.outputs['Generated']; sp = N('ShaderNodeSeparateXYZ'); L(d, sp.inputs[0]); z = sp.outputs[2]
        mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -topo if esfera_ else 0; mr.inputs['From Max'].default_value = topo; L(z, mr.inputs['Value'])
        # ondula um pouco as faixas do céu
        n0 = N('ShaderNodeTexNoise'); n0.inputs['Scale'].default_value = 2.2; n0.inputs['Detail'].default_value = 3; ad = N('ShaderNodeMath', _operation='MULTIPLY_ADD'); ad.inputs[1].default_value = .10; L(d, n0.inputs['Vector']); L(n0.outputs[0], ad.inputs[0])
        su = N('ShaderNodeMath', _operation='SUBTRACT'); su.inputs[1].default_value = .05; L(mr.outputs[0], ad.inputs[2]); L(ad.outputs[0], su.inputs[0])
        rp = N('ShaderNodeValToRGB'); L(su.outputs[0], rp.inputs[0]); el_ = rp.color_ramp.elements
        cores = [(0, cores[0]), (1, cores[1])] if len(cores) == 2 and isinstance(cores[0], str) else cores
        if isinstance(cores[0], str): cores = [(i / (len(cores) - 1), x) for i, x in enumerate(cores)]
        while len(el_) > 1: el_.remove(el_[-1])
        for i, (p, cr) in enumerate(cores):
            e = el_[0] if i == 0 else el_.new(p); e.position = p; e.color = (*lin(cr), 1)
        rp.color_ramp.interpolation = 'EASE'; cor = rp.outputs[0]
        def soma_(a, b, fac=1.):
            m = N('ShaderNodeVectorMath', _operation='MULTIPLY_ADD'); m.inputs[1].default_value = (fac,) * 3; L(b, m.inputs[0]); L(a, m.inputs[2]); return m.outputs[0]
        if estrelas:
            v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 95; L(d, v.inputs['Vector']); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .02; r.inputs['From Max'].default_value = .16; r.inputs['To Min'].default_value = 1; r.inputs['To Max'].default_value = 0; L(v.outputs[0], r.inputs['Value'])
            pw = N('ShaderNodeMath', _operation='POWER'); pw.inputs[1].default_value = 2.; L(r.outputs[0], pw.inputs[0])
            sc = N('ShaderNodeSeparateColor'); L(v.outputs[1], sc.inputs[0]); p2 = N('ShaderNodeMath', _operation='POWER'); p2.inputs[1].default_value = 4.; L(sc.outputs[0], p2.inputs[0]); m2 = N('ShaderNodeMath', _operation='MULTIPLY'); L(pw.outputs[0], m2.inputs[0]); L(p2.outputs[0], m2.inputs[1])
            fz = N('ShaderNodeMapRange'); fz.inputs['From Min'].default_value = -9. if esfera_ else .02; fz.inputs['From Max'].default_value = -8. if esfera_ else .3; L(z, fz.inputs['Value']); m3 = N('ShaderNodeMath', _operation='MULTIPLY'); L(m2.outputs[0], m3.inputs[0]); L(fz.outputs[0], m3.inputs[1])
            cc = N('ShaderNodeCombineColor'); [L(m3.outputs[0], cc.inputs[i]) for i in range(3)]; cor = soma_(cor, cc.outputs[0], 7. * estrelas)
        c.sol_dir = None
        if sol is not None:
            az, ev = sol; sd = np.array([math.sin(az * R2) * math.cos(ev * R2), math.cos(az * R2) * math.cos(ev * R2), math.sin(ev * R2)]); c.sol_dir = sd
            dt = N('ShaderNodeVectorMath', _operation='DOT_PRODUCT'); dt.inputs[1].default_value = tuple(sd); L(d, dt.inputs[0]); dd = dt.outputs['Value']
            for pot, amp in ((6, .22), (40, .45), (260, .9)):
                mx = N('ShaderNodeMath', _operation='MAXIMUM'); mx.inputs[1].default_value = 0; L(dd, mx.inputs[0]); pw = N('ShaderNodeMath', _operation='POWER'); pw.inputs[1].default_value = pot; L(mx.outputs[0], pw.inputs[0])
                vm = N('ShaderNodeVectorMath', _operation='SCALE'); vm.inputs[0].default_value = tuple(lin(scor)); L(pw.outputs[0], vm.inputs['Scale']); cor = soma_(cor, vm.outputs[0], amp * halo)
            if stam:
                r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = math.cos(stam * 1.06 * R2); r.inputs['From Max'].default_value = math.cos(stam * .96 * R2); L(dd, r.inputs['Value'])
                vm = N('ShaderNodeVectorMath', _operation='SCALE'); vm.inputs[0].default_value = tuple(lin(scor)); L(r.outputs[0], vm.inputs['Scale']); cor = soma_(cor, vm.outputs[0], 2.6)
        if nuvens:
            # nuvens pintadas: projeta a direção num "teto" para dar perspectiva
            mz = N('ShaderNodeMath', _operation='ABSOLUTE' if esfera_ else 'MAXIMUM'); mz.inputs[1].default_value = .0; L(z, mz.inputs[0]); az_ = N('ShaderNodeMath', _operation='ADD'); az_.inputs[1].default_value = .16; L(mz.outputs[0], az_.inputs[0])
            dv = N('ShaderNodeMath', _operation='DIVIDE'); dv.inputs[0].default_value = 1; L(az_.outputs[0], dv.inputs[1]); sc = N('ShaderNodeVectorMath', _operation='SCALE'); L(d, sc.inputs[0]); L(dv.outputs[0], sc.inputs['Scale'])
            mp = N('ShaderNodeMapping'); mp.inputs['Location'].default_value = (sem, sem * .37, 0); mp.inputs['Scale'].default_value = (nesc, nesc * 1.0, nesc * 1.2); L(sc.outputs[0], mp.inputs[0])
            def nz(off):
                o = N('ShaderNodeVectorMath', _operation='ADD'); o.inputs[1].default_value = off; L(mp.outputs[0], o.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.25; n.inputs['Detail'].default_value = 7; n.inputs['Roughness'].default_value = .56; n.inputs['Distortion'].default_value = .35; L(o.outputs[0], n.inputs['Vector']); return n.outputs[0]
            a = nz((0, 0, 0)); so = (0, 0, .0) if sol is None else (math.sin(sol[0] * R2) * .22, .1, .2); b = nz(so if sol is not None else (-.18, .1, .2))
            r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = dens; r.inputs['From Max'].default_value = dens + .14; r.interpolation_type = 'SMOOTHSTEP'; L(a, r.inputs['Value']); mk = N('ShaderNodeMath', _operation='MULTIPLY'); mk.inputs[1].default_value = nuvens; L(r.outputs[0], mk.inputs[0])
            df = N('ShaderNodeMath', _operation='SUBTRACT'); L(a, df.inputs[0]); L(b, df.inputs[1]); r2 = N('ShaderNodeMapRange'); r2.inputs['From Min'].default_value = -.10; r2.inputs['From Max'].default_value = .12; L(df.outputs[0], r2.inputs['Value'])
            mc = N('ShaderNodeMix', _data_type='RGBA'); mc.inputs[6].default_value = (*lin(ncor[1]), 1); mc.inputs[7].default_value = (*lin(ncor[0]), 1); L(r2.outputs[0], mc.inputs[0])
            m = N('ShaderNodeMix', _data_type='RGBA'); L(mk.outputs[0], m.inputs[0]); L(cor, m.inputs[6]); L(mc.outputs[2], m.inputs[7]); cor = m.outputs[2]
        # abaixo do horizonte
        r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -.02; r.inputs['From Max'].default_value = .0; L(z, r.inputs['Value']); m = N('ShaderNodeMix', _data_type='RGBA'); m.inputs[6].default_value = (*(lin(chao) if chao is not None else lin(cores[0][1]) * .55), 1); L(r.outputs[0], m.inputs[0]); L(cor, m.inputs[7])
        bg = N('ShaderNodeBackground'); bg.inputs[1].default_value = forca; L(cor if esfera_ else m.outputs[2], bg.inputs[0]); o = N('ShaderNodeOutputWorld'); L(bg.outputs[0], o.inputs[0])
        c.horizonte = lin(cores[0][1]) * forca

    def luz(c, az=-140, ev=42, cor='#ffe2b8', forca=3., ang=3.):
        """sol: de onde a luz vem (azimute/elevação)"""
        l = bpy.data.lights.new('sol', 'SUN'); l.energy = forca; l.color = tuple(lin(cor)); l.angle = ang * R2
        o = bpy.data.objects.new('sol', l); d = -np.array([math.sin(az * R2) * math.cos(ev * R2), math.cos(az * R2) * math.cos(ev * R2), math.sin(ev * R2)])
        from mathutils import Vector
        o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); c.s.collection.objects.link(o); return o
    def ponto(c, x, y, z, cor='fogo', forca=100., r=.1):
        l = bpy.data.lights.new('pt', 'POINT'); l.energy = forca; l.color = tuple(lin(cor)); l.shadow_soft_size = r
        o = bpy.data.objects.new('pt', l); o.location = (x, y, z); c.s.collection.objects.link(o); return o
    def painel(c, de, para=(0, 0, 0), tam=3., cor='#ffffff', forca=200.):
        l = bpy.data.lights.new('ar', 'AREA'); l.energy = forca; l.color = tuple(lin(cor)); l.size = tam
        from mathutils import Vector
        o = bpy.data.objects.new('ar', l); o.location = de; o.rotation_euler = (Vector(para) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); c.s.collection.objects.link(o); return o
    def foco(c, de, para=(0, 0, 0), ang=35, cor='#fff0d0', forca=800., suave=.4, r=.2):
        l = bpy.data.lights.new('sp', 'SPOT'); l.energy = forca; l.color = tuple(lin(cor)); l.spot_size = ang * R2; l.spot_blend = suave; l.shadow_soft_size = r
        from mathutils import Vector
        o = bpy.data.objects.new('sp', l); o.location = de; o.rotation_euler = (Vector(para) - Vector(de)).to_track_quat('-Z', 'Y').to_euler(); c.s.collection.objects.link(o); return o

    def nevoa(c, ini=12, fim=120, cor=None, forca=.9, pot=1.):
        """névoa de distância (perspectiva atmosférica)"""
        c.pos['nevoa'] = dict(cor=lin(cor) if cor is not None else c.horizonte, forca=forca); ms = c.w.mist_settings; ms.start = ini; ms.depth = fim - ini; ms.falloff = 'LINEAR' if pot == 1 else 'QUADRATIC' if pot > 1 else 'INVERSE_QUADRATIC'

    def na_tela(c, p):
        """posição na tela (0..1, 0..1 de cima para baixo) de um ponto 3D"""
        from bpy_extras.object_utils import world_to_camera_view
        from mathutils import Vector
        bpy.context.view_layer.update(); v = world_to_camera_view(c.s, c.s.camera, Vector(p)); return v.x, 1 - v.y

    def render(c, saida, amostras=None):
        import OpenEXR
        s = c.s
        if amostras: s.cycles.samples = amostras
        im = s.render.image_settings; im.media_type = 'MULTI_LAYER_IMAGE'; im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'NONE'
        s.render.filepath = saida; s.render.use_file_extension = False
        if c.sol_dir is not None: c.pos['sol_tela'] = c.na_tela(c.cde + c.sol_dir * 1000)
        bpy.ops.render.render(write_still=True)
        ch = {}
        for pt in OpenEXR.File(saida, separate_channels=True).parts:
            for k, v in pt.channels.items(): ch[k if '.' in k else pt.name() + '.' + k] = np.array(v.pixels, np.float32)
        def pega(nome, cs): return np.stack([next(ch[q] for q in ch if nome in q and q.endswith('.' + x)) for x in cs], 2)
        img = pega('Combined', 'RGB'); no = pega('Normal', 'XYZ'); mi = next(ch[q] for q in ch if 'Mist' in q)[..., None]; dep = next(ch[q] for q in ch if 'Depth' in q)
        os.remove(saida)
        return dict(img=img, normal=no, mist=mi[..., 0], prof=dep, pos=c.pos)
