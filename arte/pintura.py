# -*- coding: utf-8 -*-
"""Acabamento de pintura: névoa, brilho, cor e pinceladas sobre a imagem renderizada."""
import math
import numpy as np, cv2
from numba import njit
from nucleo import fbm, lin, _vn3

@njit(cache=True)
def _vn2(x, y, s): return _vn3(x, y, .37, s)

@njit(cache=True, fastmath=True)
def _pincel(C, H, px, py, n, R, cr, cg, cb, sd, seco, forca):
    """uma pincelada de cerdas ao longo do caminho px,py"""
    h, w = H.shape; x0 = 1e9; x1 = -1e9; y0 = 1e9; y1 = -1e9
    ac = np.zeros(n)
    for i in range(n):
        x0 = min(x0, px[i]); x1 = max(x1, px[i]); y0 = min(y0, py[i]); y1 = max(y1, py[i])
        if i: ac[i] = ac[i - 1] + math.hypot(px[i] - px[i - 1], py[i] - py[i - 1])
    L = ac[n - 1] + 1e-6
    X0 = max(0, int(x0 - R - 1)); X1 = min(w - 1, int(x1 + R + 2)); Y0 = max(0, int(y0 - R - 1)); Y1 = min(h - 1, int(y1 + R + 2))
    nb = 2.6 if R < 6 else 4.2
    for y in range(Y0, Y1 + 1):
        for x in range(X0, X1 + 1):
            bd = 1e18; bu = 0.; bs = 0.
            for i in range(max(1, n - 1)):
                j = min(i + 1, n - 1)
                dx = px[j] - px[i]; dy = py[j] - py[i]; l2 = dx * dx + dy * dy; qx = x - px[i]; qy = y - py[i]
                t = 0. if l2 < 1e-9 else (qx * dx + qy * dy) / l2; t = 0. if t < 0 else 1. if t > 1 else t
                ex = qx - dx * t; ey = qy - dy * t; d = ex * ex + ey * ey
                if d < bd: bd = d; bu = ac[i] + math.sqrt(l2) * t; bs = 1. if dx * qy - dy * qx > 0 else -1.
            d = math.sqrt(bd) / R
            if d >= 1.08: continue
            s = d * bs; u = bu / R
            e = _vn2(u * .9 + sd, bs * 3.1 + sd * .7, 5) * .12
            if d > 1 + e - .04 and R > 2: continue
            b = _vn2(s * nb + sd * 3.3, u * .22 + sd, 3) * .65 + _vn2(s * nb * 2.3 - sd, u * .35, 9) * .35     # cerdas
            f = bu / L
            a = min(1., (1 + e - d) * max(1.5, R * .55)) * forca
            if R > 2.2:
                q = b * .5 + .5 - max(0., f - (1 - seco)) / max(seco, 1e-3) * .9
                a *= min(1., max(0., q * 4 + .35))
            if a <= 0: continue
            k = 1 + b * .06
            C[y, x, 0] += (cr * k - C[y, x, 0]) * a; C[y, x, 1] += (cg * k - C[y, x, 1]) * a; C[y, x, 2] += (cb * k - C[y, x, 2]) * a
            hh = (.45 + b * .5 + .35 * d * d) * min(1.2, R / 7.)
            H[y, x] += (hh - H[y, x]) * a

@njit(cache=True, fastmath=True)
def _camada(C, H, REF, TX, TY, CO, R, esp, lim, lmin, lmax, jit, seco, forca, sem, prot):
    np.random.seed(sem); h, w = H.shape; g = max(1., R * esp); nx = int(w / g) + 2; ny = int(h / g) + 2; N = nx * ny
    od = np.random.permutation(N); px = np.zeros(24); py = np.zeros(24); ct = 0
    for q in range(N):
        i = od[q]; gx = (i % nx + np.random.random() - .5) * g; gy = (i // nx + np.random.random() - .5) * g
        x = min(w - 1, max(0, int(gx))); y = min(h - 1, max(0, int(gy)))
        r0 = REF[y, x, 0]; g0 = REF[y, x, 1]; b0 = REF[y, x, 2]
        if lim > 0:
            er = abs(C[y, x, 0] - r0) * .8 + abs(C[y, x, 1] - g0) + abs(C[y, x, 2] - b0) * .6
            if er < lim * prot[y, x]: continue
        co = CO[y, x]; ml = int(lmin + (lmax - lmin) * (co * .7 + np.random.random() * .3)); ml = min(ml, 23)
        fx = gx; fy = gy; px[0] = fx; py[0] = fy; n = 1; ox = 0.; oy = 0.; st = R * .9
        sg = 1. if np.random.random() < .5 else -1.
        for k in range(ml):
            xi = min(w - 1, max(0, int(fx))); yi = min(h - 1, max(0, int(fy)))
            if k > lmin:
                dr = abs(REF[yi, xi, 0] - r0) + abs(REF[yi, xi, 1] - g0) + abs(REF[yi, xi, 2] - b0)
                dc = abs(REF[yi, xi, 0] - C[yi, xi, 0]) + abs(REF[yi, xi, 1] - C[yi, xi, 1]) + abs(REF[yi, xi, 2] - C[yi, xi, 2])
                if dr > dc + .02 or dr > .22: break
            dx = TX[yi, xi] * sg; dy = TY[yi, xi] * sg
            if k and dx * ox + dy * oy < 0: dx = -dx; dy = -dy
            if k: dx = dx * .6 + ox * .4; dy = dy * .6 + oy * .4
            m = math.sqrt(dx * dx + dy * dy) + 1e-9; dx /= m; dy /= m
            fx += dx * st; fy += dy * st; px[n] = fx; py[n] = fy; n += 1; ox = dx; oy = dy
            if fx < -R or fy < -R or fx > w + R or fy > h + R or n > 22: break
        v = 1 + (np.random.random() - .5) * 2 * jit; j1 = (np.random.random() - .5) * jit * .9; j2 = (np.random.random() - .5) * jit * .9
        _pincel(C, H, px, py, n, R * (.8 + np.random.random() * .4), r0 * v * (1 + j1), g0 * v, b0 * v * (1 + j2), np.random.random() * 900, seco, forca); ct += 1
    return ct

def tom(x):
    """curva de filme simples (linear -> sRGB)"""
    a, b, c, d, e = 2.51, .03, 2.43, .59, .14
    x = np.maximum(x, 0) * .72; y = np.clip((x * (a * x + b)) / (x * (c * x + d) + e), 0, 1)
    return np.where(y <= .0031308, y * 12.92, 1.055 * y ** (1 / 2.4) - .055)

def _sat(I, s):
    l = (I * np.array([.3, .59, .11], np.float32)).sum(2, keepdims=True); return l + (I - l) * s

def luzes(r):
    """névoa + brilho + raios, ainda em luz linear"""
    I = np.nan_to_num(r['img'], nan=0, posinf=50).astype(np.float32); p = r['pos']; H, W = I.shape[:2]
    ceu = r['prof'] > 4000
    if p['nevoa']:
        m = np.clip(r['mist'], 0, 1) * p['nevoa']['forca']; m = np.where(ceu, 0, m)[..., None].astype(np.float32); I = I * (1 - m) + p['nevoa']['cor'].astype(np.float32) * m
    if p.get('raios') and p.get('sol_tela'):
        sx, sy = p['sol_tela']; sx *= W; sy *= H; src = np.where(ceu[..., None], np.minimum(I, 3.), 0).astype(np.float32); ac = np.zeros_like(src); q = src; n = 0
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        for i in range(36):
            k = 1 - i / 36 * .75; mp = cv2.remap(src, sx + (xx - sx) * k, sy + (yy - sy) * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ac += mp * (1 - i / 36); n += 1 - i / 36
        I = I + np.maximum(ac / n - .25, 0) * p['raios']
    if p['brilho']:
        s = np.maximum(I - p['limiar'], 0); s = np.minimum(s, 12.); g = np.zeros_like(I)
        for sg, w in ((W * .006, .45), (W * .025, .32), (W * .09, .23)):
            f = max(1, int(sg / 4)); t = cv2.resize(s, (max(1, W // f), max(1, H // f)), interpolation=cv2.INTER_AREA); t = cv2.GaussianBlur(t, (0, 0), sg / f); g += cv2.resize(t, (W, H), interpolation=cv2.INTER_LINEAR) * w
        I = I + g * p['brilho']
    return I * p['exp']

def cor_final(I, p):
    S = tom(I).astype(np.float32); c = p['contraste']
    if c != 1: S = np.clip(S, 0, 1); S = S + (c - 1) * (S - .5) * 4 * S * (1 - S)
    S = _sat(S, p['sat'] * 1.06); l = S.mean(2, keepdims=True)
    if p.get('frio') is not None: S = S + (1 - l) ** 3 * (np.asarray(p['frio'], np.float32) - .5) * .5
    if p.get('quente') is not None: S = S + l ** 2 * (np.asarray(p['quente'], np.float32) - .5) * .35
    return np.clip(S, 0, 1)

def pinta(r, W2=800, sem=0, forte=1.):
    p = r['pos']; I = cor_final(luzes(r), p); H, W = I.shape[:2]; e = W2 / W; H2 = int(round(H * e))
    S = np.clip(cv2.resize(I, (W2, H2), interpolation=cv2.INTER_CUBIC), 0, 1).astype(np.float32); u = W2 / 800
    N = cv2.resize(r['normal'], (W2, H2), interpolation=cv2.INTER_LINEAR)
    ceu = cv2.resize((r['prof'] > 4000).astype(np.float32), (W2, H2))
    # direção das pinceladas: acompanha as formas; no céu, um vento suave
    base = cv2.GaussianBlur(S, (0, 0), 1.6 * u); Jxx = np.zeros((H2, W2), np.float32); Jxy = Jxx.copy(); Jyy = Jxx.copy()
    for ch in [base[..., i] for i in range(3)] + [cv2.GaussianBlur(N[..., i], (0, 0), 1.6 * u) * .22 for i in range(3)]:
        gx = cv2.Sobel(ch, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(ch, cv2.CV_32F, 0, 1, ksize=3); Jxx += gx * gx; Jxy += gx * gy; Jyy += gy * gy
    yy, xx = np.mgrid[0:H2:8, 0:W2:8].astype(np.float32)
    th = fbm(xx / W2 * 2.4, yy / W2 * 2.4, sem * 3.7, 3, 11) * 1.5 + .12; th = cv2.resize(th.astype(np.float32), (W2, H2), interpolation=cv2.INTER_CUBIC)
    def suaviza(s):
        a, b, c = (cv2.GaussianBlur(q, (0, 0), s) for q in (Jxx, Jxy, Jyy)); k = 6e-5
        a = a + k * np.sin(th) ** 2; c = c + k * np.cos(th) ** 2; b = b - k * np.sin(th) * np.cos(th)
        l = np.sqrt((a - c) ** 2 + 4 * b * b); an = .5 * np.arctan2(2 * b, a - c) + math.pi / 2; return np.cos(an).astype(np.float32), np.sin(an).astype(np.float32), np.clip(l / (a + c + 1e-9), 0, 1).astype(np.float32)
    C = np.empty_like(S); m = cv2.GaussianBlur(S, (0, 0), 30 * u); C[:] = np.clip(m * .92 + .02, 0, 1); A = np.zeros((H2, W2), np.float32)
    # onde há detalhe, pincel fino; em céu e chão lisos, deixa a pincelada larga aparecer
    gm = np.zeros((H2, W2), np.float32)
    for i in range(3): q = cv2.GaussianBlur(S[..., i], (0, 0), 1.0 * u); gm += np.abs(cv2.Sobel(q, cv2.CV_32F, 1, 0)) + np.abs(cv2.Sobel(q, cv2.CV_32F, 0, 1))
    gm = cv2.GaussianBlur(np.minimum(gm, 1.2), (0, 0), 5 * u); liso = 1 - np.clip(gm / .16, 0, 1)
    f = forte
    #      raio  espaço limiar lmin lmax  jit  seco força suav ref
    #      raio  espaço limiar lmin lmax  jit  seco força suav ref  liso (quanto as áreas lisas resistem a esta camada)
    for i, (R, es, li, l0, l1, ji, se, fo, sv, bl, lz) in enumerate([
            (34, .5, 0., 3, 7, .10, .5, .97, 14, 10., 0), (19, .6, .03, 3, 8, .085, .55, .95, 9, 5., .6), (10, .75, .04, 3, 9, .065, .55, .94, 6, 2.6, 2.2),
            (5.2, .85, .045, 2, 9, .045, .5, .94, 3.6, 1.3, 4.), (2.7, 1.0, .05, 2, 8, .025, .35, .94, 2.4, .6, 5.), (1.45, 1.15, .06, 1, 6, .008, .2, .9, 1.7, .01, 5.)]):
        TX, TY, CO = suaviza(sv * u); ref = cv2.GaussianBlur(S, (0, 0), bl * u) if bl > .1 else S
        _camada(C, A, ref, TX, TY, CO, R * u * (f if R > 3 else 1), es, li, l0, l1, ji, se, fo, 1000 * sem + i, 1 + liso * lz)
    # devolve um pouco de nitidez onde há detalhe
    det = S - cv2.GaussianBlur(S, (0, 0), 2.2 * u); C = C + det * .38 * p.get('detalhe', 1.)
    # relevo da tinta e textura da tela
    A = cv2.GaussianBlur(A, (0, 0), .7 * u); gx = cv2.Sobel(A, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(A, cv2.CV_32F, 0, 1, ksize=3)
    rel = np.clip(-(gx * .7 + gy * .72), -1, 1) * .026
    yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32); rng = np.random.RandomState(sem + 5); gr = cv2.GaussianBlur(rng.randn(H2, W2).astype(np.float32), (0, 0), .9 * u) * 1.6
    tela = (np.sin(xx * 2.05 / u) * np.sin(yy * 2.05 / u)) * .006 + gr * .011
    C = C * (1 + (rel + tela)[..., None] * (1.2 - C * .4)) + (rel * .25)[..., None]
    v = p['vinheta']
    if v:
        d = np.sqrt(((xx / W2 - .5) / .62) ** 2 + ((yy / H2 - .48) / .66) ** 2); C = C * (1 - v * np.clip(d - .62, 0, 1) ** 1.6 * 1.5)[..., None]
    return (np.clip(C, 0, 1) * 255 + .5).astype(np.uint8)
