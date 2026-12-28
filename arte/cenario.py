# -*- coding: utf-8 -*-
"""Cenários das cartas: climas de luz, terrenos, água, plantas, montanhas, nuvens, interiores e partículas.

Quase tudo recebe a cena `c` como primeiro argumento. O último terreno criado fica
em c.alt(x, y), e `no(c, peça, x, y)` apoia a peça nele.
"""
from nucleo import *
from objetos import *

RS = np.random.RandomState
def suave(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mistv(a, b, t): t = np.asarray(t, float)[..., None]; return lin(a) * (1 - t) + lin(b) * t

# ------------------------------------------------------------------ clima: céu, sol, luz de preenchimento e névoa
# cores do céu do horizonte ao alto; sol/luz em (azimute, elevação): azimute 0 é o fundo da cena, 180 é atrás da câmera
CLIMAS = {
    'poente-rosa':    dict(ceu=[(0, '#f9c08f'), (.22, '#ee8f8a'), (.6, '#8a5fa0'), (1, '#37407f')], scor='#ffd9a0', luz=('#ffb070', 4.0), cheia=('#a9a4ff', .9), nuv=(.85, '#ffd6b0', '#95608f', .48), sol=(12, 7), chave=(14, 18)),
    'noite-azul':     dict(ceu=[(0, '#4a70b0'), (.3, '#1f3f85'), (1, '#0b1644')], scor='#cfe0ff', luz=('#c3d4ff', 2.0), cheia=('#4a6cc0', .6), nuv=(.4, '#6f8fd0', '#1c2f68', .54), sol=None, chave=(-50, 48), est=1.),
    'mar-turquesa':   dict(ceu=[(0, '#e2f6ee'), (.3, '#8ad8d4'), (1, '#2b8fb5')], scor='#fff6d8', luz=('#fff0d0', 3.4), cheia=('#bfeaff', .7), nuv=(.8, '#ffffff', '#a0d2da', .52), sol=None, chave=(-120, 42)),
    'deserto':        dict(ceu=[(0, '#fbe0a6'), (.35, '#f4b878'), (1, '#d9825f')], scor='#fff0c0', luz=('#ffd9a0', 3.8), cheia=('#ffb9a0', .7), nuv=(.4, '#fff0d0', '#e0a080', .56), sol=None, chave=(-105, 28)),
    'menta':          dict(ceu=[(0, '#f5f7e2'), (.4, '#c0e7d0'), (1, '#74bfae')], scor='#fffbe0', luz=('#fff6dd', 2.9), cheia=('#c8f0e0', .8), nuv=(.6, '#ffffff', '#a8d8c8', .52), sol=None, chave=(-130, 45)),
    'roxo-noite':     dict(ceu=[(0, '#b070b0'), (.3, '#5f3d92'), (1, '#1e1448')], scor='#ffe0ff', luz=('#e0ccff', 2.0), cheia=('#7a5ad0', .7), nuv=(.5, '#a878c8', '#3a2668', .53), sol=None, chave=(-60, 42), est=1.),
    'cinza-ambar':    dict(ceu=[(0, '#f0b768'), (.18, '#b08f7d'), (.6, '#6b6f7d'), (1, '#3f4552')], scor='#ffc56a', luz=('#ffc078', 3.4), cheia=('#9fb0c8', .9), nuv=(1., '#d6bd9f', '#565a6a', .44), sol=(-16, 8), chave=(-20, 20)),
    'amarelo':        dict(ceu=[(0, '#fff3c6'), (.35, '#fbd76c'), (1, '#eea53c')], scor='#fffbe0', luz=('#fff0c0', 3.4), cheia=('#ffd9a0', .8), nuv=(.6, '#fffbe6', '#f0b860', .52), sol=None, chave=(-125, 38)),
    'rosa-verde':     dict(ceu=[(0, '#ffe6dc'), (.4, '#f7b6c0'), (1, '#d47fa5')], scor='#fff4e0', luz=('#fff0e0', 3.1), cheia=('#ffc8d8', .8), nuv=(.7, '#fff6f2', '#e898b0', .5), sol=None, chave=(-125, 40)),
    'floresta-noite': dict(ceu=[(0, '#5a9a84'), (.3, '#22544f'), (1, '#081f26')], scor='#d8ffe8', luz=('#c4eed6', 1.9), cheia=('#3f8a7a', .6), nuv=(.35, '#6aa890', '#12343a', .54), sol=None, chave=(-45, 48), est=.7),
    'lilas':          dict(ceu=[(0, '#fce8ee'), (.4, '#cfb8e8'), (1, '#8a78c8')], scor='#fff6f0', luz=('#fff2ee', 3.0), cheia=('#d0c0ff', .8), nuv=(.7, '#fff6fb', '#b49ad8', .5), sol=None, chave=(-125, 40)),
    'ardosia':        dict(ceu=[(0, '#cbd8df'), (.4, '#8299ac'), (1, '#3f5268')], scor='#f0f6ff', luz=('#e8f0ff', 2.6), cheia=('#a8c0d8', .8), nuv=(.9, '#dfe8ee', '#5a6f84', .46), sol=None, chave=(-115, 40)),
    'noite-ciano':    dict(ceu=[(0, '#6accd0'), (.3, '#1f7492'), (1, '#08223f')], scor='#d8ffff', luz=('#c4f2ff', 2.0), cheia=('#2f8aa8', .7), nuv=(.4, '#7ad0d8', '#15506a', .53), sol=None, chave=(-55, 45), est=.9),
    'pessego':        dict(ceu=[(0, '#fff2e0'), (.4, '#fdcba6'), (1, '#ee9078')], scor='#fff4d8', luz=('#ffe8c8', 3.3), cheia=('#ffd0b8', .8), nuv=(.7, '#fff8ee', '#f2a88c', .5), sol=None, chave=(-120, 36)),
    'vinho-dourado':  dict(ceu=[(0, '#f5b95e'), (.25, '#bb4c4c'), (.7, '#5f1d3c'), (1, '#2a0d26')], scor='#ffd070', luz=('#ffc478', 3.4), cheia=('#c070a0', .8), nuv=(.75, '#f0a060', '#6a2040', .49), sol=(-10, 6), chave=(-16, 17), est=.25),
    'azul-claro':     dict(ceu=[(0, '#f5fafb'), (.4, '#b8dbf0'), (1, '#5f9fd6')], scor='#fffbe8', luz=('#fff6e4', 3.3), cheia=('#c0dcff', .8), nuv=(.85, '#ffffff', '#a4c4e4', .5), sol=None, chave=(-125, 44)),
}
def clima(c, nome, sol='padrao', chave=None, nuvens=None, dens=None, nesc=1., nevoa=(9, 110), nforca=.85, luz=1., cheia=1., est=None, forca=1., stam=2.2, halo=1., topo=.6, chao=None, ang=3., ceu=None, scor=None, ncor=None, lcor=None, semente=None, cazim=None):
    """monta céu + luzes; sol=None tira o disco do sol; chave=(az,ev) muda a direção da luz principal"""
    _CAM[0] = c.cde[:2].copy(); k = CLIMAS[nome]; s = k['sol'] if sol == 'padrao' else sol; nv = k['nuv']
    c.ceu(ceu or k['ceu'], sol=s, scor=scor or k['scor'], stam=stam, halo=halo, nuvens=nv[0] if nuvens is None else nuvens, ncor=ncor or (nv[1], nv[2]), nesc=nesc, estrelas=k.get('est', 0) if est is None else est, dens=dens or nv[3], forca=forca, topo=topo, chao=chao, semente=semente)
    ch = chave or (k['chave'] if sol == 'padrao' or sol is None else (sol[0], max(sol[1], 14)))
    if luz: c.luz(ch[0], ch[1], lcor or k['luz'][0], k['luz'][1] * luz, ang)
    if cheia: c.luz(cazim if cazim is not None else (ch[0] + 150 if abs((ch[0] + 180) % 360 - 180) > 60 else (170 if ch[0] < 0 else -170)), 35, k['cheia'][0], k['cheia'][1] * cheia, 25)
    if nevoa: c.nevoa(nevoa[0], nevoa[1], forca=nforca)
    c.alt = lambda x, y: np.zeros(np.broadcast(x, y).shape); return k

def em(c, u, v, d):
    """ponto 3D que aparece em (u,v) da tela (0..1, de cima para baixo) à distância d da câmera"""
    import bpy
    from mathutils import Vector
    bpy.context.view_layer.update(); cam = c.s.camera; m = cam.matrix_world; h = math.tan(cam.data.angle / 2) * d; w = h * c.W / c.H
    return np.array(m @ Vector(((u * 2 - 1) * w, (1 - v * 2) * h, -d)))

def no(c, peca, x, y, e=1., rz=0, dz=0., rx=0, ry=0):
    """apoia a peça no chão da cena"""
    return peca.poe(x, y, float(np.asarray(c.alt(np.array([x]), np.array([y])))[0]) + dz, e, rz, rx, ry)
def chaoz(c, x, y): return float(np.asarray(c.alt(np.array([float(x)]), np.array([float(y)])))[0])

# ------------------------------------------------------------------ terrenos
def _leque(y0, y1, nx, ny, larg, pot=2.2, abre=.75):
    t = np.linspace(0, 1, ny) ** pot; y = y0 + (y1 - y0) * t; u = np.linspace(-1, 1, nx); U, Y = np.meshgrid(u, y, indexing='ij'); return U * (larg + abre * (Y - y0)), Y

def terreno(c, h, cor, cor2=None, ac='terra', y=(-14, 110), larg=9, nx=200, ny=250, mancha=.35, sem=0, cfn=None, pot=2.2):
    """h(X,Y) -> altura; cor2 aparece em manchas; cfn(X,Y,Z,C) ajusta a cor"""
    X, Y = _leque(y[0], y[1], nx, ny, larg, pot); Z = h(X, Y); t = np.clip(.5 + fbm(X * mancha, Y * mancha, sem + 5, 4, 7) * 1.5, 0, 1); C = mistv(cor, cor2 if cor2 is not None else escurecer(cor, .25), t)
    if cfn: C = cfn(X, Y, Z, C)
    grade(X, Y, Z, C, ac).poe(); c.alt = lambda a, b: h(np.asarray(a, float), np.asarray(b, float))

_CAM = [None]
def _livre(X, Y, centro):
    """distância ao corredor entre a câmera e o centro da cena (para o terreno não tampar a vista)"""
    a = np.array(centro, float); 
    if _CAM[0] is None: return np.hypot(X - a[0], Y - a[1])
    b = _CAM[0] - a; L2 = max(1e-6, b @ b); t = np.clip(((X - a[0]) * b[0] + (Y - a[1]) * b[1]) / L2, 0, 1.4); return np.hypot(X - a[0] - b[0] * t, Y - a[1] - b[1] * t)

def relevo(amp=1.5, esc=.07, plano=3.5, centro=(0, 0), sem=0, det=.05, sobe=0., vale=0., borda=8.):
    """altura com área plana em volta do centro; sobe = inclinação para o fundo; vale = lados mais altos"""
    def h(X, Y):
        k = suave(plano, plano + borda, _livre(X, Y, centro)); z = (fbm(X * esc, Y * esc, sem, 3, 3) + .35) * amp * k + fbm(X * .6, Y * .6, sem, 3, 5) * det * 2
        return z + sobe * np.clip(Y - centro[1] - plano, 0, None) + vale * np.clip(np.abs(X - centro[0]) - plano, 0, None) ** 1.2 * .3
    return h

def gramado(c, cor='#6f8f3c', cor2='#4d7434', h=None, n=9000, alto=.16, area=None, flores=0, fcores=('branco', 'amarelo', 'coral'), sem=0, **k):
    """colinas de grama, com folhas de capim perto da câmera"""
    terreno(c, h or relevo(sem=sem), cor, cor2, 'grama', sem=sem, **k)
    if n: capim(c, n, area, alto, cor, clarear(cor, .18), sem)
    if flores: florada(c, flores, area, fcores, sem=sem)

def capim(c, n=9000, area=None, alto=.16, cor='#6f8f3c', cor2=None, sem=0, z=None, fora=()):
    """folhas finas; area=(x0,x1,y0,y1); padrão = leque à frente da câmera"""
    q = RS(sem + 77); y0 = c.cde[1]
    if area is None: t = q.rand(n) ** 1.7; y = y0 + 2.0 + t * 24; x = c.cde[0] + q.uniform(-1, 1, n) * (1.2 + .55 * (y - y0))
    else: x = q.uniform(area[0], area[1], n); y = q.uniform(area[2], area[3], n)
    for fx, fy, fr in fora: ok = np.hypot(x - fx, y - fy) > fr; x, y = x[ok], y[ok]
    n = len(x); zz = np.asarray(c.alt(x, y)) if z is None else np.full(n, z); tuf = np.clip(.75 + fbm(x * .5, y * .5, 3, 2, 9) * 1.3, .25, 1.6)
    L_ = alto * tuf * q.uniform(.5, 1.3, n); a = q.uniform(0, 2 * math.pi, n); w = L_ * q.uniform(.05, .09, n) + .004; dx, dy = np.cos(a), np.sin(a); b = q.uniform(.15, .7, n) * L_; ba = a + math.pi / 2 + q.uniform(-.5, .5, n); bx_, by_ = np.cos(ba) * b, np.sin(ba) * b
    P0 = np.stack([x, y, zz - .01], 1); W_ = np.stack([dx * w, dy * w, 0 * w], 1); B = np.stack([bx_, by_, 0 * b], 1); Uz = np.stack([0 * L_, 0 * L_, L_], 1)
    V = np.stack([P0 - W_, P0 + W_, P0 + W_ * .7 + B * .3 + Uz * .55, P0 - W_ * .7 + B * .3 + Uz * .55, P0 + B + Uz], 1).reshape(-1, 3); o = np.arange(n)[:, None] * 5
    F4 = np.array([[0, 1, 2, 3]]) + o; F3 = np.array([[3, 2, 4]]) + o; t = q.rand(n, 1); base = lin(cor) * (1 - t) + lin(cor2 if cor2 is not None else clarear(cor, .2)) * t; base = base * q.uniform(.75, 1.2, (n, 1)); C = np.stack([base * .55, base * .55, base, base, base * 1.2], 1).reshape(-1, 3)
    P.nova(V, F3, F4, C, 'folha').poe()

def _florzinha(cor, h=.22, r=.05, n=6, miolo='amarelo'):
    p = [grade(*np.array([[[0, .35 * r, 0], [0, -.35 * r, 0]], [[r, .45 * r, .15 * r], [r, -.45 * r, .15 * r]]]).transpose(2, 0, 1), cor, 'folha').rz(i * 360 / n) for i in range(n)]; return soma(p).ry(18).mv(0, 0, h) + esfera(r * .32, miolo, 'fosco', 6).mv(0, 0, h + r * .05) + tubo([(0, 0, 0), (.01, 0, h)], .006, '#5c7d38', 'folha', 3)
def florada(c, n=300, area=None, cores=('branco', 'amarelo', 'coral'), alto=.24, r=.055, sem=0, fora=()):
    q = RS(sem + 55); y0 = c.cde[1]
    if area is None: t = q.rand(n) ** 1.5; y = y0 + 2.4 + t * 26; x = c.cde[0] + q.uniform(-1, 1, n) * (1.2 + .55 * (y - y0))
    else: x = q.uniform(area[0], area[1], n); y = q.uniform(area[2], area[3], n)
    for fx, fy, fr in fora: ok = np.hypot(x - fx, y - fy) > fr; x, y = x[ok], y[ok]
    z = np.asarray(c.alt(x, y)); k = q.randint(len(cores), size=len(x))
    for i, cr in enumerate(cores):
        m = k == i
        if m.any(): replica(_florzinha(cr, alto, r, miolo='amarelo' if cr != 'amarelo' else 'tijolo'), [(a, b, d, q.uniform(.7, 1.5), q.uniform(0, 360), q.uniform(-14, 14), q.uniform(-14, 14)) for a, b, d in zip(x[m], y[m], z[m])], .12, q).poe()

def dunas(c, cor='#e6bd80', cor2='#d39a5c', amp=2.2, sem=0, plano=4., esc=.055, centro=(0, 0), ondas=.022, **k):
    def h(X, Y):
        r = _livre(X, Y, centro); w = X * esc + .5 * fbm(X * .05, Y * .05, sem, 2, 4); v = Y * esc * 1.7 + fbm(X * .04, Y * .04, sem + 3, 2, 5); s = 1 - np.abs(((v + .5 * np.sin(w * 3)) % 1) * 2 - 1); a = s ** 1.5 + .4 * fbm(X * .07, Y * .07, sem, 2, 6)
        return a * amp * suave(plano, plano + 9, r) + ondas * np.sin((Y * 1.0 + .5 * X + 2.4 * fbm(X * .35, Y * .35, sem, 3, 8)) * 9) * np.exp(-np.clip(Y - c.cde[1], 0, None) / 16)
    terreno(c, h, cor, cor2, 'terra', sem=sem, mancha=.1, nx=230, ny=330, **k)

def nevado(c, amp=1.6, sem=0, cor='#eef4fb', cor2='#cfdff0', plano=3.5, **k): terreno(c, relevo(amp, .06, plano, sem=sem, det=.03, **{q: k.pop(q) for q in ('centro', 'sobe', 'vale', 'borda') if q in k}), cor, cor2, 'neve', sem=sem, **k)

def caminho(c, pts, larg=.7, cor='#d8b98a', borda=None, ac='terra', dz=.025):
    """trilha que segue o terreno; pts=[(x,y),...]"""
    p = curva([(x, y, 0) for x, y in pts], 14); d = np.gradient(p[:, :2], axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; n = np.stack([-d[:, 1], d[:, 0]], 1); u = np.linspace(-1, 1, 9); w = larg / 2 * (1 + .18 * fbm(np.arange(len(p)) * .21, 0, 0, 3, 5) * 2)
    X = p[:, 0:1] + n[:, 0:1] * u * w[:, None]; Y = p[:, 1:2] + n[:, 1:2] * u * w[:, None]; Z = c.alt(X, Y) + dz * (1 - np.abs(u) ** 3) - .02 * (np.abs(u) > .95); t = np.clip(np.abs(u) ** 3 * .7 + fbm(X * 2, Y * 2, 1, 3, 4) * .5, 0, 1); grade(X, Y, Z, mistv(cor, borda if borda is not None else escurecer(cor, .3), t), ac).poe()

def xadrez(c, c1='marfim', c2='#3a2b3c', passo=1., z=0., ac='polido', area=(-13, 13, -9, 44), h=None, k=1, falta=0., sem=0, esp=0.):
    """tabuleiro até o horizonte; h(X,Y) ondula; falta = fração de casas que somem"""
    x = np.arange(area[0], area[1]); y = np.arange(area[2], area[3]); q = RS(sem); I, J = np.meshgrid(x, y, indexing='ij'); I, J = I.ravel(), J.ravel()
    if falta: ok = q.rand(len(I)) > falta * suave(2, 14, np.hypot(I, J)) * 1.6; I, J = I[ok], J[ok]
    g = np.linspace(0, 1, k + 1); gu, gv = np.meshgrid(g, g, indexing='ij'); gu, gv = gu.ravel(), gv.ravel(); m = len(gu); X = (I[:, None] + gu) * passo; Y = (J[:, None] + gv) * passo; Z = np.full(X.shape, float(z)) if h is None else z + h(X, Y); o = np.arange(len(I))[:, None, None] * m
    f = np.array([[a * (k + 1) + b, (a + 1) * (k + 1) + b, (a + 1) * (k + 1) + b + 1, a * (k + 1) + b + 1] for a in range(k) for b in range(k)]); C = np.where((((I + J) % 2) == 0)[:, None, None], lin(c1), lin(c2)) * np.ones((1, m, 1)) * q.uniform(.9, 1.08, (len(I), 1, 1))
    P.nova(np.stack([X, Y, Z], 2).reshape(-1, 3), None, (f[None] + o).reshape(-1, 4), C.reshape(-1, 3), ac).poe()
    if falta or esp: replica(caixa(passo, passo, esp or .25, c2, 'fosco', .001), [((i + .5) * passo, (j + .5) * passo, z - (esp or .25) - .004, 1, 0) for i, j in zip(I, J)]).poe()
    c.alt = (lambda a, b: np.full(np.broadcast(a, b).shape, float(z))) if h is None else (lambda a, b: z + h(np.asarray(a, float), np.asarray(b, float)))

# ------------------------------------------------------------------ água
def mar(c, cor='#1f6f86', tipo='mar', z=0., onda=0., longe=500, larg=16, crista=None, furo=None, dirv=25, sem=0, nx=200, ny=300, h=None):
    """mar até o horizonte; onda = altura das ondas; furo=(x,y,raio,fundo) faz um redemoinho"""
    X, Y = _leque(c.cde[1] - 4, longe, nx, ny, larg, 2.8, 1.); Z = np.zeros_like(X); C = np.broadcast_to(lin(cor), X.shape + (3,)).copy()
    def alt(X, Y):
        X, Y = np.asarray(X, float), np.asarray(Y, float); Z = np.zeros(np.broadcast(X, Y).shape)
        if onda:
            q = RS(sem + 3)
            for i in range(7):
                a = (dirv + q.uniform(-38, 38)) * R2; L_ = q.uniform(2.2, 9.); f = (X * math.sin(a) + Y * math.cos(a)) * 2 * math.pi / L_ + q.uniform(0, 6.28) + fbm(X * .12, Y * .12, i, 2, 4) * 2.2; Z = Z + (1 - np.abs(np.sin(f / 2)) * 2) * L_ / 9 * .42
            Z = Z * onda * (.7 + fbm(X * .08, Y * .08, sem, 2, 5))
        if h is not None: Z = Z + h(X, Y)
        if furo: r = np.hypot(X - furo[0], Y - furo[1]) / furo[2]; Z = Z * suave(0, 1.5, r) - furo[3] / (1 + (r * 2.2) ** 2.4) * (1 - suave(.9, 1.9, r) * .92)
        return Z
    Z = alt(X, Y)
    if onda: t = suave(onda * .25, onda * 1.1, Z); C = C * (1 - .55 * t[..., None]) + lin(crista if crista is not None else clarear(cor, .75)) * .55 * t[..., None]; C *= (1 - .35 * suave(0, -onda, Z))[..., None]
    if furo:
        a = np.arctan2(Y - furo[1], X - furo[0]); r = np.hypot(X - furo[0], Y - furo[1]) / furo[2]; e = np.sin(a * 3 + np.log(r + .08) * 7 + fbm(X, Y, 0, 3, 3) * 1.6); t = suave(.45, .95, e) * suave(2.1, .5, r) * suave(.05, .3, r); C = C * (1 - .8 * t[..., None]) + lin('#eefaf8') * .8 * t[..., None]; C *= (1 - .75 * suave(.45, .02, r))[..., None]
    grade(X, Y, Z + z, C, tipo).poe(); c.alt = lambda a, b: alt(a, b) + z

def lago(c, x=0, y=6, rx=4, ry=2.4, z=.03, cor='#3f7f92', tipo='marespelho', margem='#c9b48a', sem=0):
    a = np.linspace(0, 2 * math.pi, 90); r = np.linspace(0, 1, 14); A, R = np.meshgrid(a, r, indexing='ij'); k = 1 + .16 * fbm(np.cos(A) * 1.4, np.sin(A) * 1.4, sem, 3, 4); X = x + np.cos(A) * R * rx * k; Y = y + np.sin(A) * R * ry * k
    grade(X, Y, np.full(X.shape, z), cor, tipo).poe()
    if margem is not None: R2_ = .97 + .13 * R; X = x + np.cos(A) * R2_ * rx * k; Y = y + np.sin(A) * R2_ * ry * k; grade(X, Y, z + .035 * np.sin(np.clip(R, 0, 1) * math.pi) - .01, margem, 'terra').poe()

def espuma(c, x, y, rx, ry, n=160, cor='#f4fbfb', sem=0, z=.02):
    q = RS(sem); a = q.uniform(0, 6.283, n); k = 1 + np.abs(q.normal(0, .13, n)); replica(esfera((1, 1, .3), cor, 'neve', 7), [(x + math.cos(i) * rx * j, y + math.sin(i) * ry * j, z + chaoz(c, x + math.cos(i) * rx * j, y + math.sin(i) * ry * j), q.uniform(.02, .09), 0) for i, j in zip(a, k)]).poe()

# ------------------------------------------------------------------ pedra, montanha, vulcão, ilhas
def rocha(r=.6, cor='#8a8478', sem=0, achat=.75, musgo=None, n=44):
    q = RS(sem); p = esfera(1., cor, 'pedra', n); N_ = q.normal(size=(16, 3)); N_ /= np.linalg.norm(N_, axis=1, keepdims=True); D = q.uniform(.62, .95, 16)
    def f(V):
        for a, d in zip(N_, D): t = np.maximum(0, V @ a - d); V = V - t[:, None] * a * .92
        return V * (1 + .10 * fbm(V[:, 0] * 3, V[:, 1] * 3, V[:, 2] * 3 + sem, 3, 5))[:, None] * np.array([r, r * q.uniform(.75, 1.1), r * achat])
    p.deforma(f); p.pinta(lambda V, C: C * (.8 + .35 * np.clip(V[:, 2:3] / r + .5, 0, 1)) * (1 + .3 * fbm(V[:, 0] * 2 / r, V[:, 1] * 2 / r, V[:, 2] * 2 / r, 3, 2))[:, None])
    if musgo is not None: p.pinta(lambda V, C: np.where((V[:, 2:3] > r * achat * (.35 + .5 * fbm(V[:, 0] * 2 / r, V[:, 1] * 2 / r, 0, 2, 3)[:, None])), lin(musgo), C))
    return p.mv(0, 0, r * achat * .55)

def rochas(c, n=14, area=(-6, 6, -4, 14), r=(.15, .6), cor='#8a8478', sem=0, fora=(), musgo=None):
    q = RS(sem + 31); M = [rocha(1., cor, i + sem, q.uniform(.55, .95), musgo, 26) for i in range(4)]; T = [[] for _ in M]
    for _ in range(n):
        for _ in range(20):
            x, y = q.uniform(area[0], area[1]), q.uniform(area[2], area[3])
            if all(math.hypot(x - a, y - b) > d for a, b, d in fora): break
        e = q.uniform(*r); T[q.randint(4)].append((x, y, chaoz(c, x, y) - e * .3, e, q.uniform(0, 360)))
    for m, t in zip(M, T):
        if t: replica(m, t, .14, q).poe()

def _crista(x, y, z, oc, s): return 1 - np.abs(fbm(x, y, z, oc, s)) * 2.3
def pico(h=6., r=5., cor='#76839c', neve='#f3f7fc', linha=.52, sem=0, ruga=.28, fino=1.35, base=None, n=(150, 90), ac='pedra'):
    """uma montanha com neve no alto; base em z=0"""
    a = np.linspace(0, 2 * math.pi, n[0]); t = np.linspace(0, 1, n[1]); A, T = np.meshgrid(a, t, indexing='ij'); X, Y = np.cos(A) * T, np.sin(A) * T; cr = _crista(X * 2.1, Y * 2.1, sem * 3.1, 5, 6)
    Z = (1 - T) ** fino * (1 + .10 * np.cos(A * 3 + sem)) + ruga * (cr - .55) * (T * (1 - T) * 3.2) ** .8; Z = np.clip(Z, -.02, None); k = 1 + .12 * fbm(np.cos(A) * 1.3, np.sin(A) * 1.3, sem, 3, 3); C = mistv(cor, escurecer(cor, .45), np.clip(.55 - cr * .45 + .2, 0, 1))
    if base is not None: b = suave(.34, .08, Z)[..., None]; C = C * (1 - b) + lin(base) * b
    if neve is not None: s = suave(linha - .03, linha + .05, Z + .22 * (cr - .6) + .05 * fbm(X * 9, Y * 9, 0, 2, 8)); C = C * (1 - s[..., None]) + lin(neve) * s[..., None]
    return grade(X * r * k, Y * r * k, Z * h, C, ac)

def serra(c, y=60, alto=12, cor='#6f7fa0', neve=None, larg=None, sem=0, fundo=14, esc=1., linha=.6, z=0., nx=260):
    """linha de montanhas ao fundo"""
    L_ = larg or y * 1.1; x = np.linspace(-L_, L_, nx); v = np.linspace(0, 1, 26); X, V_ = np.meshgrid(x, v, indexing='ij'); e = 1.6 / alto * esc; cr = _crista(X * e * .5, V_ * .9, sem * 2.3, 5, 4); H_ = (.45 + .55 * cr) * (.7 + .6 * fbm(X * e * .18, 0, sem, 2, 9)); Z = np.sin(np.clip(V_, 0, 1) * math.pi / 2) * H_ * alto
    C = mistv(cor, escurecer(cor, .35), np.clip(1 - cr, 0, 1))
    if neve is not None: s = suave(linha, linha + .1, Z / alto + .1 * fbm(X * e * 3, V_ * 5, 0, 3, 2)); C = C * (1 - s[..., None]) + lin(neve) * s[..., None]
    grade(X, y + V_ * fundo, Z + z - .3, C, 'pedra').poe()

def vulcao(h=5., r=5., cor='#4a3a40', lava='#ff7a2a', rios=5, sem=0, ativo=True):
    n = (190, 110); a = np.linspace(0, 2 * math.pi, n[0]); t = np.linspace(0, 1, n[1]); A, T = np.meshgrid(a, t, indexing='ij'); X, Y = np.cos(A) * T, np.sin(A) * T; rc = .16; cr = _crista(X * 2.6, Y * 2.6, sem, 5, 6); Z = np.where(T > rc, np.clip(1 - (T - rc) / (1 - rc), 0, 1) ** 1.55, 1 - np.clip((rc - T) / rc, 0, 1) ** .8 * .16) + .13 * (cr - .6) * (np.clip(T - .1, 0, 1) * (1 - T) * 3) ** .8 + .03 * np.cos(A * 5 + 1) * np.exp(-((T - rc) / .06) ** 2)
    C = mistv(cor, escurecer(cor, .5), np.clip(1 - cr, 0, 1)); s = grade(X * r, Y * r, Z * h, C, 'pedra')
    if ativo:
        q = RS(sem + 4); s = s + cil(r * rc * .82, r * rc * .82, .02, '#ffb04a', 'luz', 40).mv(0, 0, h * .90)
        for i in range(rios):
            b = -math.pi / 2 + (i - (rios - 1) / 2) * 1.0 + q.uniform(-.25, .25); L_ = q.uniform(.45, .95); tt = np.linspace(rc * .7, rc + (1 - rc) * L_, 60); an = b + np.cumsum(q.normal(0, .035, 60)) * (1 + 0 * tt); u = np.linspace(-1, 1, 5); w = (.012 + .022 * (1 - (tt - tt[0]) / (tt[-1] - tt[0])) ** .6) * (1 + .3 * np.sin(np.arange(60) * .7)); w[-3:] *= [.8, .5, .1]
            TT = tt[:, None] + 0 * u; AA = an[:, None] + u * w[:, None] / np.maximum(TT, .05) * 1.; from scipy.ndimage import map_coordinates
            ZZ = map_coordinates(Z, [((AA % (2 * math.pi)) / (2 * math.pi) * (n[0] - 1)).ravel(), (TT * (n[1] - 1)).ravel()], order=1).reshape(TT.shape); s = s + grade(np.cos(AA) * TT * r, np.sin(AA) * TT * r, ZZ * h + .03 + .03 * (1 - u ** 2), mistv(lava, '#ffd060', np.clip(1 - np.abs(u) * 1.2, 0, 1) * np.ones((60, 1))), 'luzf')
    return s

def fumaca(pts, r0=.3, r1=1.2, cor='#cfc6c8', n=26, sem=0, ac='nuvem', c2=None):
    """coluna de fumaça ao longo de pts, engrossando"""
    q = RS(sem); p = curva(pts, 8); L_ = []; b = esfera(1., 'branco', ac, 22)
    for i in range(n):
        t = i / (n - 1); o = p[int(t * (len(p) - 1))]; r = r0 + (r1 - r0) * t; k = mistura(cor, c2 if c2 is not None else clarear(cor, .4), t)
        for j in range(3): e = r * q.uniform(.55, 1.); d = q.normal(0, .42, 3) * r; m = b.copia().esc(e); m.deforma(lambda V: V * (1 + .16 * fbm(V[:, 0] * 2.4 / e, V[:, 1] * 2.4 / e, V[:, 2] * 2.4 / e + i + j * 9, 2, 3))[:, None]); m.pinta(lambda V, C: k * np.ones_like(C)); L_.append(m.mv(*(o + d)))
    return soma(L_)

def ilhota(r=3., h=.8, areia='#ecd2a0', verde='#6f8f45', sem=0, praia=.42):
    """ilha baixa no mar; topo quase plano com z=h"""
    a = np.linspace(0, 2 * math.pi, 110); t = np.linspace(0, 1, 40); A, T = np.meshgrid(a, t, indexing='ij'); k = 1 + .16 * fbm(np.cos(A) * 1.2, np.sin(A) * 1.2, sem, 3, 3); X, Y = np.cos(A) * T * r * k, np.sin(A) * T * r * k; Z = h * (1 - suave(.25, 1.0, T) * 1.25) + .05 * fbm(X * 1.4, Y * 1.4, 0, 3, 4); s = suave(praia, praia - .16, T + .1 * fbm(X, Y, 1, 3, 2)) if verde is not None else 0 * T
    return grade(X, Y, Z, mistv(areia, verde if verde is not None else areia, s), 'terra')

def ilha_voadora(r=3., h=3.4, topo='#7a9a48', pedra_='#8f7c6c', sem=0, mound=.25, franja=True):
    """pedaço de terra flutuando; topo perto de z=0 (sobe até mound no centro)"""
    a = np.linspace(0, 2 * math.pi, 150); t = np.linspace(0, 1, 40); A, T = np.meshgrid(a, t, indexing='ij'); k = 1 + .22 * fbm(np.cos(A) * 1.5, np.sin(A) * 1.5, sem, 3, 3); X, Y = np.cos(A) * r * k, np.sin(A) * r * k; Z = mound * (1 - T ** 2) + .04 * fbm(X * T, Y * T, 0, 3, 5) - .10 * T ** 8; s = grade(X * T, Y * T, Z, mistv(topo, escurecer(topo, .25), np.clip(.5 + 1.4 * fbm(X * T * .8, Y * T * .8, 2, 3, 5), 0, 1)), 'grama')
    cr = _crista(np.cos(A) * 1.9, np.sin(A) * 1.9, T * 1.5 + sem, 5, 7); R_ = (1 - T) ** .72 * (1 + .22 * (cr - .5) * np.sin(T * math.pi)); Zb = -.10 - h * T ** 1.15 * (1 + .25 * fbm(np.cos(A) * 2, np.sin(A) * 2, T * 2, 3, 8)) ; C = mistv(pedra_, escurecer(pedra_, .5), np.clip(1.1 - cr, 0, 1)); g = suave(.07, .02, T)[..., None]; C = C * (1 - g) + lin(topo) * .8 * g
    s = s + grade(X * R_, Y * R_, Zb, C, 'pedra')
    if franja:
        q = RS(sem + 9); L_ = []
        for i in range(70): b = q.uniform(0, 2 * math.pi); kk = 1 + .22 * float(fbm(math.cos(b) * 1.5, math.sin(b) * 1.5, sem, 3, 3)); L_.append(tubo([(math.cos(b) * r * kk * .985, math.sin(b) * r * kk * .985, -.06), (math.cos(b) * r * kk * 1.01, math.sin(b) * r * kk * 1.01, -.12 - q.uniform(.05, .5))], [.03, .006], escurecer(topo, .2), 'folha', 4))
        s = s + soma(L_)
    s.alt = lambda x, y: mound * (1 - (np.hypot(x, y) / r) ** 2); return s

# ------------------------------------------------------------------ nuvens
def nuvens3d(c, lista, cor='#fff8f2', sem=0):
    """lista de (x,y,z,largura[,rz])"""
    M = [nuvem(2., cor, sem + i) for i in range(min(3, len(lista)))]
    for i, t in enumerate(lista): M[i % len(M)].poe(t[0], t[1], t[2], t[3] / 2, t[4] if len(t) > 4 else 0)
def mar_nuvens(c, z=0., n=70, area=(-26, 26, -6, 70), cor='#fff4ee', c2=None, sem=0, e=(1.6, 4.5), vao=()):
    """tapete de nuvens visto de cima"""
    q = RS(sem + 12); M = [nuvem(2., cor, sem + i, achat=.5) for i in range(3)]; T = [[], [], []]
    for i in range(n):
        y = area[2] + (area[3] - area[2]) * q.rand() ** 1.3; x = q.uniform(area[0], area[1]) * (.35 + .65 * (y - area[2]) / (area[3] - area[2])) if area[3] > 30 else q.uniform(area[0], area[1])
        if any(math.hypot(x - a, y - b) < d for a, b, d in vao): continue
        k = q.uniform(*e) * (.8 + .02 * max(0, y)) / 2; T[i % 3].append((x, y, z - k * .75 + q.uniform(-.25, .2), k, q.uniform(0, 360)))
    for m, t in zip(M, T):
        if t: replica(m, t, .05, q).poe()
    X, Y = _leque(area[2] - 6, 300, 60, 80, abs(area[1]), 2.2, 1.); grade(X, Y, z - .9 + .5 * fbm(X * .16, Y * .16, sem, 4, 3), c2 if c2 is not None else cor, 'nuvem').poe(); c.alt = lambda a, b: np.full(np.broadcast(a, b).shape, float(z))

# ------------------------------------------------------------------ árvores e plantas
def _folhas(cent, R_, n, cor, cor2, tam, q, achat=.8, ac='folha', cai=0.):
    """nuvem de folhinhas em volta dos centros; mais claras em cima e por fora"""
    cent = np.asarray(cent, float); R_ = np.broadcast_to(np.asarray(R_, float), (len(cent),)); k = q.choice(len(cent), n, p=R_ ** 2 / (R_ ** 2).sum()); d = q.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); u = q.rand(n) ** .38; p = cent[k] + d * (R_[k] * u)[:, None] * [1, 1, achat]
    nn = d + q.normal(0, .55, (n, 3)) + [0, 0, .35]; nn /= np.linalg.norm(nn, axis=1, keepdims=True); a = np.cross(nn, q.normal(size=(n, 3))); a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-9
    if cai: a = a * (1 - cai) + np.array([0, 0, -1.]) * cai; a /= np.linalg.norm(a, axis=1, keepdims=True)
    b = np.cross(nn, a); s = tam * q.uniform(.6, 1.35, n)[:, None]; V = np.stack([p - a * s, p + b * s * .48 + nn * s * .12, p + a * s, p - b * s * .48 + nn * s * .12], 1).reshape(-1, 3); F = np.arange(n * 4).reshape(-1, 4)
    zz = p[:, 2]; l = np.clip((zz - zz.min()) / (np.ptp(zz) + 1e-6) * .5 + (d[:, 2] * .5 + .5) * .5, 0, 1) * (.35 + .65 * u); C = (lin(cor) * (1 - l[:, None]) + lin(cor2) * l[:, None]) * q.uniform(.72, 1.22, (n, 1)); return P.nova(V, None, F, np.repeat(C, 4, 0), ac)

def arvore(h=4., cor='#3f6f34', cor2='#9ab64a', tronco='#5a3d2a', sem=0, n=5200, tam=.11, copa=1., seca=False, larga=1., grossa=1., prof=3, raiz=True, cai=0., miolo=True):
    """árvore com galhos recursivos; cor (sombra) e cor2 (luz) das folhas; seca=True tira as folhas"""
    q = RS(sem + 100); G = []; pon = []
    def ramo(p, d, L_, r, k):
        ps = [p]; rs = [r]
        for i in range(5): d = d + q.normal(0, .12, 3) + np.array([0, 0, .06 if k else .15]); d = d / np.linalg.norm(d); p = p + d * L_ / 5; ps.append(p); rs.append(r * (1 - (i + 1) / 5 * .42))
        G.append(tubo(ps, rs, varia(tronco, q, .01, .1, .1), 'casca', 10 if k < 2 else 6, liso=2))
        if k >= prof - 1: pon.append(p)
        if k >= prof: return
        m = q.randint(3, 5) if k == 0 else q.randint(2, 4); a0 = q.uniform(0, 360)
        for j in range(m):
            a = (a0 + j * 360 / m + q.uniform(-25, 25)) * R2; inc = q.uniform(.55, 1.05) * larga; v = d + np.array([math.cos(a) * inc, math.sin(a) * inc, q.uniform(-.05, .25)]); ramo(p, v / np.linalg.norm(v), L_ * q.uniform(.60, .80), rs[-1] * q.uniform(.62, .78), k + 1)
    r0 = h * .055 * grossa; ramo(np.zeros(3), np.array([q.uniform(-.1, .1), q.uniform(-.1, .1), 1.]), h * .40, r0, 0); s = soma(G)
    if raiz: s = s + soma([tubo([(0, 0, h * .06), (math.cos(a) * r0 * 1.3, math.sin(a) * r0 * 1.3, h * .02), (math.cos(a) * r0 * 2.8, math.sin(a) * r0 * 2.8, -.04)], [r0 * .7, r0 * .5, r0 * .12], tronco, 'casca', 7, liso=3) for a in np.arange(5) * 1.2566 + q.uniform(0, 1)])
    if not seca:
        R_ = h * .15 * copa
        if miolo: s = s + soma([esfera((R_ * .62, R_ * .62, R_ * .5), escurecer(cor, .45), 'fosco', 9).mv(*p) for p in pon])
        s = s + _folhas(pon, R_, n, cor, cor2, tam * h / 4, q, cai=cai)
    s.pontas = pon; return s

def cerejeira(h=4., sem=0, **k): return arvore(h, **{**dict(cor='#c86a90', cor2='#ffd9e2', tronco='#4a3034', sem=sem, larga=1.25), **k})
def outono(h=4., sem=0, **k): return arvore(h, **{**dict(cor='#a8421f', cor2='#f2b03c', sem=sem), **k})
def salgueiro(h=4., cor='#5f8a4a', cor2='#b9cf74', sem=0, tronco='#5a4632', n=46):
    """copa de fios que caem"""
    q = RS(sem + 8); s = arvore(h, cor, cor2, tronco, sem, 1800, .10, .8, larga=1.2); L_ = []; pon = s.pontas
    for i in range(n * 3):
        p = pon[q.randint(len(pon))] + q.normal(0, h * .06, 3); zf = max(.25, p[2] * q.uniform(.15, .55)); o = p[:2] / (np.linalg.norm(p[:2]) + .1) * h * .07; f = curva([p, p + [o[0], o[1], .05], (p[0] + o[0] * 1.6, p[1] + o[1] * 1.6, zf)], 7); m = 26; t = q.rand(m); I = (t * (len(f) - 1)).astype(int); V = f[I]; a = q.uniform(0, 6.28, m); w = h * .022; d = np.stack([np.cos(a) * w * .5, np.sin(a) * w * .5, 0 * a], 1); dn = np.array([0, 0, -w * 1.5]); VV = np.stack([V, V + d + dn * .5, V + dn, V - d + dn * .5], 1).reshape(-1, 3); C = lin(cor) + (lin(cor2) - lin(cor)) * np.repeat(q.rand(m), 4)[:, None]; L_.append(P.nova(VV, None, np.arange(m * 4).reshape(-1, 4), C, 'folha'))
    r = s + soma(L_); r.pontas = pon; return r
def pinheiro(h=3., cor='#23472f', sem=0, neve=None, n=6):
    q = RS(sem); s = torno([(h * .035, 0), (h * .026, h * .3), (0, h * .8)], '#4a3423', 'casca', 7)
    for i in range(n):
        z = h * (.14 + i * .80 / n); r = h * .25 * (1 - i / (n + .6)); k = varia(cor, q, .015, .1, .12); L_ = 16; a = np.linspace(0, 2 * math.pi, L_ * 2 + 1); t = np.linspace(0, 1, 5); A, T = np.meshgrid(a, t, indexing='ij'); de = np.where(np.arange(L_ * 2 + 1) % 2 == 0, 1., .80)[:, None]; R_ = r * T ** .85 * (1 - (1 - de) * T); Z = z + h * .28 * (1 - T ** .8) - .04 * h * T * (de < 1); C = mistv(clarear(k, .10), escurecer(k, .3), 1 - T)
        if neve is not None: C = C * (1 - .8 * (T[..., None] < .72)) + lin(neve) * .8 * (T[..., None] < .72)
        s = s + grade(R_ * np.cos(A), R_ * np.sin(A), Z, C, 'folha')
    return s
def cipreste(h=3., cor='#2f5236', sem=0):
    return arvoreta(h, cor, sem, .16, 1.0)
def arvoreta(h=2.2, cor='#4f7a3a', sem=0, larg=.32, alto=.72, cor2=None, n=900, tam=.05):
    """árvore simples para o fundo: copa única"""
    q = RS(sem + 5); C0 = [(q.normal(0, h * larg * .32), q.normal(0, h * larg * .32), h * (1 - alto / 2) + q.uniform(-.5, .5) * h * alto * .55) for _ in range(7)]; r = h * larg * .72; s = torno([(h * .035, 0), (h * .022, h * .5)], '#59402c', 'casca', 7)
    return s + soma([esfera((r * .8, r * .8, r * .85), escurecer(cor, .4), 'fosco', 9).mv(*p) for p in C0]) + _folhas(C0, r, n, cor, cor2 if cor2 is not None else clarear(cor, .28), tam * h, q, 1.05)
def palmeira(h=3.6, sem=0, cor='#4f8a3f', cocos=True, incl=.9):
    q = RS(sem + 2); t = curva([(0, 0, 0), (incl * .25, 0, h * .4), (incl * .7, 0, h * .8), (incl, 0, h)], 8); s = tubo(t, np.linspace(.13, .075, len(t)), '#9a7650', 'casca', 10); p = t[-1]
    s = s + soma([toro(.125 - .05 * i / 14, .012, '#7c5c3c', 'casca', 14, 5).mv(*t[int(i / 14 * (len(t) - 1))]) for i in range(1, 14)])
    for i in range(11):
        a = i * 360 / 11 + q.uniform(-10, 10); L_ = h * .42 * q.uniform(.85, 1.1); u = np.linspace(0, 1, 15); X = L_ * u * (1 - .12 * u); Z = h * .11 * np.sin(u * 2.4) - h * .20 * u ** 2.6; f = [tubo(np.stack([X, 0 * X, Z], 1), np.linspace(.02, .004, 15), cor, 'folha', 4)]; V = []; C = []
        for j in range(2, 15):
            for sg in (-1, 1):
                w = h * .12 * math.sin(min(1, u[j] * 1.02) * math.pi) ** .6 + .02; b = np.array([X[j], 0, Z[j]]); d = np.array([w * .55, sg * w, -w * .45]); V += [b, b + d * .5 + [w * .16, 0, .0], b + d, b + d * .5 - [w * .16, 0, 0]]; k = varia(cor, q, .01, .1, .2); C += [k * .8, k, k * 1.2, k]
        s = s + (soma(f) + P.nova(V, None, np.arange(len(V)).reshape(-1, 4), np.array(C), 'folha')).rz(a).mv(*p)
    if cocos: s = s + soma([esfera(.09, '#6b4428', 'casca', 12).mv(p[0] + math.cos(a) * .1, math.sin(a) * .1, p[2] - .1) for a in (0, 2, 4)])
    s.topo = p; return s
def arbusto(r=.5, cor='#4f7a3a', sem=0, n=900, flores=None):
    q = RS(sem + 6); C0 = [(q.uniform(-.6, .6) * r, q.uniform(-.4, .4) * r, r * q.uniform(.35, .7)) for _ in range(6)]; s = soma([esfera(r * .42, escurecer(cor, .45), 'fosco', 9).mv(*p) for p in C0]) + _folhas(C0, r * .55, n, cor, clarear(cor, .25), r * .12, q, .9)
    if flores is not None: s = s + _folhas(C0, r * .62, 90, flores, clarear(flores, .3), r * .10, q, .9)
    return s
def junco(n=16, h=1.1, cor='#6f8a45', sem=0, espiga=True, r=.35):
    q = RS(sem); L_ = []
    for i in range(n):
        x, y = q.normal(0, r, 2); hh = h * q.uniform(.6, 1.15); b = q.normal(0, .14, 2) * h; L_.append(tubo([(x, y, 0), (x + b[0] * .4, y + b[1] * .4, hh * .6), (x + b[0], y + b[1], hh)], [.016, .012, .004], varia(cor, q), 'folha', 4, liso=3))
        if espiga and i % 3 == 0: L_.append(tubo([(x, y, 0), (x + .01, y, hh * 1.1)], .01, cor, 'folha', 4) + cp3((x + .01, y, hh * .92), (x + .01, y, hh * 1.12), .035, '#6b4326'))
    return soma(L_)
def cp3(a, b, r, cor, ac='fosco'): a, b = np.array(a, float), np.array(b, float); return tubo([a, a + (b - a) * .05, b - (b - a) * .05, b], [r * .6, r, r, r * .6], cor, ac, 9)
def cipo(A, B, flecha=.6, cor='#5a7a3c', r=.02, folhas_=14, sem=0):
    A, B = np.array(A, float), np.array(B, float); q = RS(sem); t = np.linspace(0, 1, 18); p = A + (B - A) * t[:, None] - np.array([0, 0, 1.]) * (flecha * 4 * t * (1 - t))[:, None]; L_ = [tubo(p, r, cor, 'folha', 5)]
    for i in range(folhas_): L_.append(folha(.18, cor, w=.10).rx(q.uniform(-40, 40)).ry(q.uniform(20, 80)).rz(q.uniform(0, 360)).mv(*p[q.randint(18)]))
    return soma(L_)

def espalha(c, modelos, n, area, esc=(.7, 1.3), fora=(), sem=0, dz=-.03, tint=.12, incl=0, foco_=1.):
    """distribui modelos no terreno; area=(x0,x1,y0,y1), fora=[(x,y,r)] áreas livres"""
    q = RS(sem + 21); T = [[] for _ in modelos]; feitos = []
    for _ in range(n * 6):
        if len(feitos) >= n: break
        v = q.rand() ** foco_; y = area[2] + (area[3] - area[2]) * v; k = 1. if area[3] - area[2] < 20 else (.35 + .65 * v); x = (area[0] + area[1]) / 2 + (q.rand() - .5) * (area[1] - area[0]) * k
        if any(math.hypot(x - a, y - b) < d for a, b, d in fora): continue
        feitos.append(1); T[q.randint(len(modelos))].append((x, y, chaoz(c, x, y) + dz, q.uniform(*esc), q.uniform(0, 360), q.uniform(-incl, incl), q.uniform(-incl, incl)))
    for m, t in zip(modelos, T):
        if t: replica(m, t, tint, q).poe()
def pinhal(c, n=60, area=(-26, 26, 6, 60), cor='#23472f', h=3., fora=(), sem=0, neve=None, esc=(.6, 1.4)): espalha(c, [pinheiro(h, cor, i, neve) for i in range(3)], n, area, esc, fora, sem)
def bosque(c, n=40, area=(-26, 26, 6, 60), cor='#4f7a3a', h=2.6, fora=(), sem=0, cor2=None, esc=(.7, 1.3), nf=700): espalha(c, [arvoreta(h, varia(cor, RS(i), .02, .1, .12), i, cor2=cor2, n=nf) for i in range(3)], n, area, esc, fora, sem)
def troncos(c, n=26, area=(-9, 9, 0, 34), cor='#3a2f35', h=12., r=(.16, .42), fora=(), sem=0, ac='casca', galhos=True):
    """floresta de troncos altos, copas fora do quadro"""
    q = RS(sem + 41); M = []
    for i in range(3):
        p = curva([(0, 0, -.1), (q.uniform(-.2, .2), 0, h * .35), (q.uniform(-.4, .4), 0, h * .7), (q.uniform(-.5, .5), 0, h)], 6); m = tubo(p, np.interp(np.linspace(0, 1, len(p)), [0, .06, 1], [1.7, 1., .6]), cor, ac, 12)
        if galhos: m = m + soma([tubo([p[k], p[k] + np.array([math.cos(a) * 1.6, math.sin(a) * .8, .9]), p[k] + np.array([math.cos(a) * 3.2, math.sin(a) * 1.6, 1.2])], [.34, .2, .05], cor, ac, 6, liso=4) for k, a in ((9, .3), (12, 2.7), (15, 1.), (14, 4.))])
        M.append(m)
    T = [[] for _ in M]
    for _ in range(n):
        for _ in range(30):
            v = q.rand(); y = area[2] + (area[3] - area[2]) * v; x = q.uniform(area[0], area[1]) * (.5 + .5 * v)
            if all(math.hypot(x - a, y - b) > d for a, b, d in fora): break
        T[q.randint(3)].append((x, y, chaoz(c, x, y), 1., q.uniform(0, 360), q.uniform(*r)))
    for m, t in zip(M, T):
        for x, y, z, _, rz, e in t: m.poe(x, y, z, (e, e, 1.), rz)

# ------------------------------------------------------------------ cidade e interiores
def vila(c, n=16, area=(-6, 6, 8, 16), sem=0, esc=(.8, 1.2), fora=(), altas=.4, acesa=.6, vira=25, tipo='mista'):
    q = RS(sem + 61); f = []
    for _ in range(n * 30):
        if len(f) >= n: break
        x, y = q.uniform(area[0], area[1]), q.uniform(area[2], area[3])
        if any(math.hypot(x - a, y - b) < 1.25 * esc[0] for a, b in f) or any(math.hypot(x - a, y - b) < d for a, b, d in fora): continue
        f.append((x, y)); e = q.uniform(*esc)
        m = predio(q, q.uniform(.8, 1.1), q.uniform(.8, 1.1), q.uniform(1.3, 2.4), acesa=acesa) if q.rand() < altas else casa(['creme', 'salmao', 'mostarda', 'ceu', 'menta', 'rosinha', 'bege'][q.randint(7)], ['tijolo', 'ferrugem', 'petroleo', 'chumbo'][q.randint(4)], q.uniform(1., 1.3), 1., q.uniform(.8, 1.1), q.uniform(.6, 1.), acesa=acesa > .3, sem=i_(q))
        no(c, m, x, y, e, q.uniform(-vira, vira), -.08)
def i_(q): return int(q.randint(999))
def rua(c, n=7, larg=2.6, sem=0, acesa=.6, piso='#8a8078', y0=-7, cores=None, curva_=0., alt=(2.2, 4.2), z=0.):
    """rua estreita em perspectiva, casas dos dois lados"""
    q = RS(sem + 71); pedras(c, (-larg / 2 - .4, larg / 2 + .4, y0 - 4, y0 + n * 1.5 + 8), piso, sem, z)
    for sg in (-1, 1):
        y = y0
        for i in range(n): w = q.uniform(1.2, 1.8); y += w / 2; m = predio(q, w, 1.6, q.uniform(*alt), (cores[q.randint(len(cores))] if cores else None), acesa=acesa); m.rz(90 if sg < 0 else -90).poe(sg * (larg / 2 + .8) + curva_ * (y - y0) ** 2 * .01, y, z); y += w / 2 + .03
def pedras(c, area=(-2, 2, -10, 20), cor='#8a8078', sem=0, z=0., p=.30):
    """calçamento de pedra"""
    q = RS(sem + 81); T = []; ys = np.arange(area[2], area[3], p * .8)
    for j, y in enumerate(ys): T += [(x + (p / 2 if j % 2 else 0) + q.uniform(-.02, .02), y, z - .05, q.uniform(.92, 1.03), q.uniform(-5, 5)) for x in np.arange(area[0], area[1], p)]
    replica(caixa(p * .94, p * .74, .06, cor, 'pedra', .02, 2), T, .16, q).poe(); caixa(area[1] - area[0] + 1, area[3] - area[2], .04, escurecer(cor, .5), 'terra').poe((area[0] + area[1]) / 2, (area[2] + area[3]) / 2, z - .07); c.alt = lambda a, b: np.full(np.broadcast(a, b).shape, float(z))

def assoalho(w=6., d=6., cor='#9a6a3d', y0=None, z=0., larg=.28, sem=0, ac='madeira'):
    """tábuas ao longo de y"""
    q = RS(sem + 91); T = []; n = int(w / larg); L_ = []; y0 = -d / 2 if y0 is None else y0
    for i in range(n):
        y = y0 - q.uniform(0, 1.2)
        while y < y0 + d: k = q.uniform(1.4, 2.4); a, b = max(y, y0), min(y + k, y0 + d); y += k; (L_.append(caixa(larg * .97, b - a - .015, .05, varia(cor, q, .008, .08, .14), ac, .006, 2).mv((i + .5 - n / 2) * larg, (a + b) / 2, z - .05)) if b - a > .05 else None)
    return soma(L_) + caixa(w, d, .04, escurecer(cor, .8), 'fosco', .001).mv(0, y0 + d / 2, z - .10)
def parede(w, h, cor='petroleo', furos=(), e=.12, listra=None, passo=.36, rodape='creme', ac='fosco', bolinha=None):
    """parede em pé, face para -y, base em z=0; furos=[(x,z,w,h)] (centro x, base z)"""
    xs = sorted({-w / 2, w / 2, *[f[0] - f[2] / 2 for f in furos], *[f[0] + f[2] / 2 for f in furos]}); zs = sorted({0., float(h), *[float(f[1]) for f in furos], *[float(f[1] + f[3]) for f in furos]}); L_ = []
    for x0, x1 in zip(xs, xs[1:]):
        for z0, z1 in zip(zs, zs[1:]):
            mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
            if any(abs(mx - f[0]) < f[2] / 2 and f[1] < mz < f[1] + f[3] for f in furos): continue
            L_.append(caixa(x1 - x0, e, z1 - z0, cor, ac, .0005, 1).mv(mx, e / 2, z0))
            if listra is not None: L_ += [caixa(min(x + passo * .5, x1) - max(x, x0), .006, z1 - z0, listra, ac, .0003, 1).mv((max(x, x0) + min(x + passo * .5, x1)) / 2, -.001, z0) for x in np.arange(-w / 2, w / 2, passo) if min(x + passo * .5, x1) - max(x, x0) > .01]
            if bolinha is not None: L_ += [cil(.045, .045, .008, bolinha, ac, 10).rx(90).mv(x, 0, z) for j, z in enumerate(np.arange(.3, h, .42)) for x in np.arange(-w / 2 + .2 + (.21 if j % 2 else 0), w / 2, .42) if x0 < x < x1 and z0 < z < z1]
    if rodape is not None: L_.append(caixa(w, .05, .22, rodape, 'cetim', .008).mv(0, -.02, 0))
    return soma(L_)
def quarto(c, w=6., d=5., h=4.6, cor='petroleo', piso='#9a6a3d', jan=None, listra=None, bolinha=None, rodape='creme', lados=True, teto=False, moldura='creme', y0=-6., xad=None, cruz=True):
    """quarto visto de frente: parede do fundo em y=d; jan=(x,z,w,h) abre janela de verdade no fundo"""
    if xad is None: assoalho(w, d - y0, piso, y0).poe()
    else: xadrez(c, xad[0], xad[1], .6, area=(-int(w / 1.2) - 1, int(w / 1.2) + 1, int(y0 / .6), int(d / .6) + 1))
    js = [] if jan is None else (jan if isinstance(jan, list) else [jan]); parede(w, h, cor, js, listra=listra, bolinha=bolinha, rodape=rodape).poe(0, d, 0)
    for j in js:
        x, z, a, b = j; m = soma([caixa(.09, .16, b + .18, moldura, 'cetim', .01).mv(q, 0, -.09) for q in (-a / 2 - .03, a / 2 + .03)] + [caixa(a + .24, .20 if q < 0 else .16, .09, moldura, 'cetim', .01).mv(0, 0, q) for q in (-.09, b)])
        if cruz: m = m + caixa(.04, .06, b, moldura, 'cetim', .005) + caixa(a, .06, .04, moldura, 'cetim', .005).mv(0, 0, b * .5)
        m.poe(x, d + .02, z)
    if lados:
        for sg in (-1, 1): parede(d - y0, h, cor, listra=listra, bolinha=bolinha, rodape=rodape).rz(-90 * sg).poe(sg * w / 2, (d + y0) / 2, 0)
    if teto: caixa(w, d - y0, .1, clarear(cor, .3), 'fosco').poe(0, (d + y0) / 2, h)
    c.alt = lambda a, b: np.zeros(np.broadcast(a, b).shape)
def palco(c, w=5.2, h=5.8, cor='carmim', piso='#8a5a34', fundo=None, aberta=.55, d=5., sanefa_='carmim', franja=None):
    """palco de teatro: tábuas, cortinas abertas dos dois lados e sanefa"""
    assoalho(w + 4, d + 4, piso, -4.).poe(); caixa(w + 4, .15, 2.5, escurecer(piso, .35), 'madeira').poe(0, -4.05, -2.55)
    for sg in (-1, 1): cortina(w * .40, h, cor, 9, aberta, -sg).poe(sg * w / 2, -1.0, 0)
    sanefa(w + .4, h * .16, sanefa_, 7).poe(0, -1.25, h * .98)
    if fundo is not None: parede(w + 3, h + 2, fundo, rodape=None).poe(0, d, 0)
    c.alt = lambda a, b: np.zeros(np.broadcast(a, b).shape)

# ------------------------------------------------------------------ luzes e partículas
def halo(c, x, y=None, z=None, r=1., cor='#ffd890', forca=.5, pot=2.2):
    """brilho redondo virado para a câmera"""
    p = np.array([x, y, z], float) if y is not None else np.array(x, float); d = c.cde - p; d /= np.linalg.norm(d); a = np.cross([0, 0, 1.], d); a /= np.linalg.norm(a) + 1e-9; b = np.cross(d, a); A, R = np.meshgrid(np.linspace(0, 2 * math.pi, 41), np.linspace(0, 1, 16), indexing='ij'); V = p + (np.cos(A) * R * r)[..., None] * a + (np.sin(A) * R * r)[..., None] * b; grade(V[..., 0], V[..., 1], V[..., 2], lin(cor) * ((1 - R) ** pot * forca)[..., None], 'veu').poe()
def _petalinha(k):
    u, v = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(-1, 1, 3), indexing='ij'); return grade(u, v * .55 * np.sqrt(np.clip(1.08 - u ** 2, 0, 1)), .3 * u ** 2 + .12 * v ** 2, k, 'folha')
def pontos(c, n, caixa_, r=(.012, .035), cor='chama', ac='luz', forma='esfera', sem=0, cores=None):
    """partículas; caixa_=((x0,x1),(y0,y1),(z0,z1)); forma: esfera, estrela, petala, floco, folha, bolha, papel"""
    q = RS(sem + 51); cores = cores or [cor]; f = dict(esfera=lambda k: esfera(1, k, ac, 8), bolha=lambda k: esfera(1, k, 'vidro', 20), floco=lambda k: esfera(1, k, 'neve', 6), estrela=lambda k: chapa(estrela2d(1, .42), .35, k, ac).rx(90), brilho=lambda k: chapa(estrela2d(1, .16, 4), .1, k, ac).rx(90),
        petala=_petalinha,
        folha=lambda k: folha(2., k, w=.85, nerv=False).mv(-1, 0, 0), papel=lambda k: caixa(1.4, 1.8, .03, k, 'papel', .002, 1))[forma]
    T = [[] for _ in cores]
    for _ in range(n): T[q.randint(len(cores))].append((q.uniform(*caixa_[0]), q.uniform(*caixa_[1]), q.uniform(*caixa_[2]), r[0] + (r[1] - r[0]) * q.rand() ** 1.6, *(q.uniform(0, 360, 3) if forma not in ('estrela', 'brilho') else (q.uniform(-25, 25), 0, q.uniform(-20, 20)))))
    for k, t in zip(cores, T):
        if t: replica(f(k), t, .15 if ac not in ('luz', 'luzf') else 0., q).poe()
def nevando(c, n=420, area=None, r=(.02, .055), sem=0): y = c.cde[1]; pontos(c, n, area or ((-7, 7), (y + 1.6, y + 22), (-.2, 11)), r, 'neve', forma='floco', sem=sem)
def vagalumes(c, n=60, caixa_=((-4, 4), (-5, 8), (.2, 3.5)), cor='#e8ff9a', sem=0, r=(.012, .03)): pontos(c, n, caixa_, r, cor, 'luzF', sem=sem)
def estrelas3d(c, n=40, caixa_=((-9, 9), (10, 22), (3, 16)), r=(.05, .22), cor='#ffe8a8', sem=0, forma='estrela'): pontos(c, n, caixa_, r, cor, 'luz', forma, sem)
def chuva(c, n=800, caixa_=None, cor='#cfe2f0', L_=.55, inc=9, sem=0, r=.0045):
    q = RS(sem + 5); y = c.cde[1]; b = caixa_ or ((-8, 8), (y + 1.4, y + 18), (0, 12)); i = math.tan(inc * R2); replica(tubo([(0, 0, 0), (i * L_, 0, L_)], r, cor, 'papel', 3, ponta=False), [(q.uniform(*b[0]), q.uniform(*b[1]), q.uniform(*b[2]), q.uniform(.6, 1.3), 0) for _ in range(n)]).poe()
def aurora(c, y=40, z=9, larg=60, alto=14, cor='#5fffc0', c2='#a070ff', n=3, sem=0, forca=.55):
    q = RS(sem + 15)
    for i in range(n):
        u = np.linspace(-1, 1, 160); v = np.linspace(0, 1, 18); U, V_ = np.meshgrid(u, v, indexing='ij'); X = U * larg; Y = y + i * 6 + 7 * np.sin(U * 4 + i * 2 + q.uniform(0, 6)) + 3 * fbm(U * 6, i, sem, 3, 4); Z = z + i * 2.2 + 2.5 * np.sin(U * 3 + i) + V_ * alto * (.7 + fbm(U * 9, i * 5, 0, 2, 5)); f = forca * (V_ ** .12) * (1 - V_) ** 1.8 * np.clip(.65 + 1.4 * fbm(U * 22, i * 3, 1, 3, 6), .1, 1.6) * (1 - np.abs(U) ** 4); grade(X, Y, Z, mistv(cor, c2, V_) * f[..., None], 'veu').poe()
def galaxia(r=3., n=2600, cor='#ffe6b0', c2='#8fb0ff', bracos=2, giro=2.4, sem=0, esp=.06, tam=.016, nucleo_=True):
    """espiral de estrelas no plano xy"""
    q = RS(sem + 16); t = q.rand(n) ** .75; b = q.randint(bracos, size=n); a = b * 2 * math.pi / bracos + t * giro * math.pi + q.normal(0, .22 + .18 * (1 - t), n); R_ = t * r; T = np.stack([np.cos(a) * R_, np.sin(a) * R_, q.normal(0, esp * r * .3, n) * (1 - t * .6), tam * r / 3 * q.uniform(.5, 1.9, n) ** 1.6, 0 * a], 1); s = P(); k = np.minimum((t * 4).astype(int), 3)
    for i in range(4): s = s + replica(esfera(1, mistura(cor, c2, i / 3), 'luz', 5, 3), T[k == i])
    return s + (esfera((r * .10, r * .10, r * .07), clarear(cor, .5), 'luz', 24) if nucleo_ else P())
def espiral(R=1.5, voltas=3., r=.06, cor='carmim', ac='polido', n=160, r1=None, dentro=.02, plano='xz', passo=0.):
    """fio enrolado em espiral; passo = quanto avança por volta (mola)"""
    t = np.linspace(0, 1, n); a = t * voltas * 2 * math.pi; q = dentro + (R - dentro) * t; x, z = np.cos(a) * q, np.sin(a) * q; e = t * voltas * passo; rr = np.linspace(r if r1 is None else r1, r, n); return tubo(np.stack([x, e, z] if plano == 'xz' else [x, z, e], 1), list(rr), cor, ac, 10)
def moldura(c, tipo='folhas', cor='#1d3a2a', d=2.6, sem=0, n=46, lados='tb', e=.34, cor2=None):
    """folhagem escura bem perto da câmera, só nas bordas do quadro; lados: t(opo) b(aixo) l(esq) r(dir)"""
    q = RS(sem + 17); m = folha(1., 'branco', w=.42, nerv=False) if tipo == 'folhas' else folha(1.6, 'branco', w=.16, nerv=False); Ls = []; cor2 = cor2 if cor2 is not None else clarear(cor, .12)
    for i in range(n):
        s = lados[i % len(lados)]; k = abs(q.normal(0, .055)) - .015; u, v = (q.rand(), k) if s == 't' else (q.rand(), 1 - k) if s == 'b' else (k, q.rand()) if s == 'l' else (1 - k, q.rand())
        if s in 'tb': v = k * (1 + 2.2 * abs(u - .5) * 2) if s == 't' else 1 - k * (1 + 2.2 * abs(u - .5) * 2)
        p = em(c, u, v, d * q.uniform(.85, 1.2)); f = m.copia().esc(e * q.uniform(.6, 1.2)).rx(q.uniform(-50, 50)).ry(q.uniform(-180, 180)).rz(q.uniform(-40, 40)); co = mistura(cor, cor2, q.rand()); f.pinta(lambda V, C: co * np.ones_like(C)); Ls.append(f.mv(*p))
    soma(Ls).poe()

# ------------------------------------------------------------------ peças que se repetem nas cartas
def livro_voando(cor='carmim', ang=28, w=.7, h=.95, e=.07):
    """livro aberto batendo as capas como asas; lombada ao longo de y"""
    L_ = []
    for sg in (-1, 1):
        u = np.linspace(0, 1, 10); v = np.linspace(-.5, .5, 2); U, V_ = np.meshgrid(u, v, indexing='ij'); p = grade(sg * U * w * .95, V_ * h * .94, .03 + e * np.sin(np.clip(U * 1.25, 0, 1) * math.pi) ** .6 + .015, '#fbf4e2', 'papel'); ln = soma([caixa(w * .66, .012, .004, '#8a8070', 'papel', .0005, 1).mv(sg * w * .50, y * h, .115) for y in np.linspace(-.34, .34, 7)])
        L_.append((caixa(w, h, .025, cor, 'cetim', .004).mv(sg * w / 2, 0, 0) + p + caixa(w * .93, h * .92, e * .5, '#f3e9d2', 'papel', .002).mv(sg * w * .47, 0, .02)).ry(-ang * sg))
    return soma(L_)
def corda_(A, B, r=.015, cor='palha', flecha=0.): A, B = np.array(A, float), np.array(B, float); t = np.linspace(0, 1, 16); return tubo(A + (B - A) * t[:, None] - np.array([0, 0, 1.]) * (flecha * 4 * t * (1 - t))[:, None], r, cor, 'pano', 5)
def escada_corda(A, B, w=.34, passo=.28, cor='palha'):
    """escada de corda pendurada de A (cima) até B (baixo)"""
    A, B = np.array(A, float), np.array(B, float); L_ = np.linalg.norm(B - A); n = int(L_ / passo); s = soma([corda_(A + [x, 0, 0], B + [x, 0, 0], .012, cor) for x in (-w / 2, w / 2)]); return s + soma([tubo([A + (B - A) * (i + .5) / n + [-w / 2 - .03, 0, 0], A + (B - A) * (i + .5) / n + [w / 2 + .03, 0, 0]], .02, 'madeira', 'madeira', 6) for i in range(n)])
def pier(L_=4., w=1.1, z=.35, cor='#8a6a4a'):
    """trapiche ao longo de y, começando em y=0"""
    q = RS(4); s = soma([caixa(w, .24, .05, varia(cor, q, .01, .1, .15), 'madeira', .008, 2).mv(q.uniform(-.02, .02), i * .27 + .13, z) for i in range(int(L_ / .27))]); return s + soma([tubo([(x, y, -1.2), (x, y, z + .28)], .06, escurecer(cor, .3), 'madeira', 8) for x in (-w / 2, w / 2) for y in np.arange(.2, L_, 1.3)])
def aura(c, p, r, cor='#ffd890', forca=.5, dy=.3): halo(c, p[0], p[1] + dy, p[2], r, cor, forca)
def raio_(p0, p1, sem=0, r=.05, cor='#dff0ff'):
    q = RS(sem); a, b = np.array(p0, float), np.array(p1, float); t = np.linspace(0, 1, 11); p = a + (b - a) * t[:, None]; p[1:-1] += q.normal(0, .09, (9, 3)) * np.linalg.norm(b - a) * [1, .3, .2]; return tubo(p, np.linspace(r, r * .3, 11), cor, 'luzF', 5)

# ------------------------------------------------------------------ mundos prontos
def alga(h=1.6, cor='#3f8a5a', sem=0, n=5):
    """moita de algas compridas"""
    q = RS(sem + 3); L_ = []
    for i in range(n):
        x, y = q.normal(0, .14, 2); f = q.uniform(0, 6); hh = h * q.uniform(.6, 1.1); t = np.linspace(0, 1, 26); w = .055 * h * (1 - t ** 3) * (.7 + .3 * np.sin(t * 22 + f)); cx = x + .16 * h * np.sin(t * 4.2 + f) * t; cy = y + .08 * h * np.cos(t * 3.3 + f) * t; u = np.linspace(-1, 1, 3); k = varia(cor, q, .03, .1, .2); L_.append(grade(cx[:, None] + u * w[:, None], cy[:, None] + .03 * np.abs(u), (t * hh)[:, None] + 0 * u, mistv(escurecer(k, .4), clarear(k, .2), t[:, None] * np.ones(3)), 'folha'))
    return soma(L_)
def coral_(h=.9, cor='coral', sem=0): return arvore(h, tronco=cor, seca=True, sem=sem, larga=1.5, grossa=1.5, raiz=False, prof=3).ac('fosco')
def submerso(c, cor='#1f8596', fundo='#0a3a4a', topo='#b0f0e4', areia='#cdbb90', algas=22, bolhas=50, raios=5, corais=10, sem=0, plano=3., longe=46, amp=1.6, fora=(), luz=1.):
    """fundo do mar: água, fachos de luz, areia, algas e corais"""
    c.ceu([(0, cor), (.55, mistura(cor, topo, .45)), (1, topo)], topo=.75, chao=fundo); c.luz(15, 72, '#d8fff4', 2.6 * luz, 8); c.luz(-150, 25, clarear(cor, .4), .9, 25); c.nevoa(3, longe, forca=.96); q = RS(sem + 33); _CAM[0] = c.cde[:2].copy()
    def ca(X, Y, Z, C): k = np.clip(1 - np.abs(fbm(X * 1.1, Y * 1.1, 0, 2, 3)) * 5, 0, 1) ** 2 * np.exp(-np.clip(Y - c.cde[1], 0, None) / 22); return C * (1 + .9 * k[..., None])
    terreno(c, relevo(amp, .09, plano, sem=sem, det=.05), areia, escurecer(areia, .3), 'terra', cfn=ca)
    if algas: espalha(c, [alga(1.9, k, i) for i, k in enumerate(('#3f8a5a', '#5a8a3f', '#2f7a6a'))], algas, (-11, 11, -3, 20), (.6, 1.5), [(0, 0, plano * .75), (0, c.cde[1], 4), *fora], sem)
    if corais: espalha(c, [coral_(.9, k, i) for i, k in enumerate(('coral', 'rosa', 'laranja', 'violeta'))], corais, (-9, 9, -3, 13), (.6, 1.5), [(0, 0, plano * .7), (0, c.cde[1], 4), *fora], sem + 5); rochas(c, 9, (-8, 8, -2, 12), (.2, .8), '#6f7f80', sem, [(0, 0, plano * .7), *fora])
    for i in range(raios): x = q.uniform(-7, 7); y = q.uniform(2, 14); facho((x + 3, y + 3, 15), (x - 1, y, -1), .3, q.uniform(.7, 1.5), '#c8fff0', .07).poe()
    if bolhas: pontos(c, bolhas, ((-4, 4), (c.cde[1] + 2.5, 8), (.2, 8)), (.02, .075), '#e8fffa', 'luzf', sem=sem)
def espaco(c, a='#3a2a7a', b='#0a0a2a', neb=('#9a5ac8', '#2a2a78'), nuv=.55, est=1.5, luz=(-110, 30), lcor='#fff0dc', forca=3.2, sem=None, cheia='#5a5ad0', dens=.52):
    c.ceu([(0, b), (.5, a), (1, b)], esfera_=True, topo=.9, nuvens=nuv, ncor=neb, nesc=.55, dens=dens, estrelas=est, semente=sem); c.luz(luz[0], luz[1], lcor, forca, 2); c.luz(luz[0] + 170, 10, cheia, .5, 20); c.alt = lambda x, y: np.zeros(np.broadcast(x, y).shape); _CAM[0] = c.cde[:2].copy()
def biblioteca(c, w=4.4, d=7., h=5.4, cor='nogueira', piso='#7a4f30', fundo=True, y0=-6., sem=0):
    """corredor de estantes até o teto"""
    assoalho(w, d - y0, piso, y0).poe(); E = [estante(1.6, 2.7, 6, sem + i, cor) for i in range(3)]; T = [[] for _ in E]; k = 0
    for y in np.arange(y0 + .8, d, 1.6):
        for sg in (-1, 1):
            for z in np.arange(0, h - 1, 2.7): T[k % 3].append((sg * w / 2, y, z, 1, 90 if sg < 0 else -90)); k += 1
    if fundo:
        for x in np.arange(-w / 2 + .8, w / 2, 1.6):
            for z in np.arange(0, h - 1, 2.7): T[k % 3].append((x, d, z, 1, 0)); k += 1
    for e, t in zip(E, T): replica(e, t).poe()
    c.alt = lambda a, b: np.zeros(np.broadcast(a, b).shape)
def labirinto(c, n=13, passo=1.3, h=1.0, cor='#3f7a45', chao='#d8c79a', sem=0, larg=.5):
    """labirinto de cerca viva centrado em (0,0); devolve o caminho da entrada ao centro"""
    q = RS(sem + 7); m = n // 2; M = np.ones((n, n), int); pai = {(m, m): None}; M[m, m] = 0; P_ = [(m, m)]
    while P_:
        i, j = P_[-1]; v = [(i + a, j + b, i + a // 2, j + b // 2) for a, b in ((2, 0), (-2, 0), (0, 2), (0, -2)) if 0 < i + a < n and 0 < j + b < n and M[i + a, j + b]] if m % 2 else [(i + a, j + b, i + a // 2, j + b // 2) for a, b in ((2, 0), (-2, 0), (0, 2), (0, -2)) if 0 <= i + a < n and 0 <= j + b < n and M[i + a, j + b]]
        if not v: P_.pop(); continue
        a, b, e, f = v[q.randint(len(v))]; M[a, b] = M[e, f] = 0; pai[(a, b)] = (i, j); P_.append((a, b))
    T = [((i - m) * passo, (j - m) * passo, 0, 1, 0) for i in range(n) for j in range(n) if M[i, j]]; b_ = caixa(passo * 1.01, passo * 1.01, h, cor, 'grama', .08); replica(b_, T, .12, q).poe(); L_ = [(x + q.uniform(-.5, .5) * passo, y + q.uniform(-.5, .5) * passo, h + q.uniform(-.1, .06)) for x, y, *_ in T for _ in range(3)]
    _folhas(L_, .16, min(16000, len(L_) * 26), escurecer(cor, .1), clarear(cor, .25), .055, q).poe(); caixa(60, 60, .05, chao, 'terra').poe(0, 0, -.05); return M, lambda i, j: ((i - m) * passo, (j - m) * passo)
def corte(c, furos, cor='#6a4630', c2='#4a2f22', grama='#6f8f3c', prof=1.7, larg=16, alt=9., sem=0, pedrinhas=60, raizes=()):
    """corte do chão visto de lado: terra na frente (y=0), superfície em z=0 e tocas; furos=[contorno 2D (x,z)]"""
    q = RS(sem + 3); x = np.linspace(-larg / 2, larg / 2, 70); z = .10 * fbm(x * .5, 0, sem, 3, 3); topo_ = [(a, b) for a, b in zip(x, z)]; ct = [(-larg / 2, -alt), (larg / 2, -alt)] + topo_[::-1]
    p = chapa(ct, prof, cor, 'terra', furos=furos).rx(90).mv(0, prof, 0); p.pinta(lambda V, C: mistv(cor, c2, np.clip(.5 + fbm(V[:, 0] * .5, V[:, 2] * 1.6, sem, 4, 6) * 1.6, 0, 1)) * (1 - .45 * suave(.05, prof, V[:, 1]))[:, None]); p.poe(); caixa(larg, .1, alt, escurecer(c2, .55), 'terra', .001).poe(0, prof + .05, -alt - .02)
    def dentro(a, b): return any(((np.array(f)[:, 0].min() - .15) < a < np.array(f)[:, 0].max() + .15) and ((np.array(f)[:, 1].min() - .15) < b < np.array(f)[:, 1].max() + .15) for f in furos)
    M = [rocha(1., '#8a7a68', i + sem, .8, n=18) for i in range(3)]; T = [[], [], []]
    for i in range(pedrinhas):
        a, b = q.uniform(-larg / 3, larg / 3), -.3 - q.rand() * (alt - 1)
        if not dentro(a, b): T[i % 3].append((a, q.uniform(-.03, .05), b, q.uniform(.05, .2), q.uniform(0, 360)))
    for m, t in zip(M, T):
        if t: replica(m, t, .2, q).poe()
    h = lambda X, Y: .10 * fbm(np.asarray(X, float) * .5, 0 * np.asarray(Y, float), sem, 3, 3) + .5 * suave(2, 14, Y) * (fbm(np.asarray(X, float) * .1, np.asarray(Y, float) * .1, sem, 3, 5) + .4) * 2
    X, Y = _leque(-.02, 90, 160, 160, larg / 2, 2., 1.); grade(X, Y, h(X, Y) + .01, mistv(grama, escurecer(grama, .25), np.clip(.5 + fbm(X * .5, Y * .5, 0, 3, 3) * 1.5, 0, 1)), 'grama').poe(); c.alt = h; capim(c, 2600, (-larg / 2, larg / 2, -.02, 1.6), .22, grama, clarear(grama, .2)); capim(c, 700, (-larg / 2, larg / 2, -.05, .02), .3, grama)
def oval(x, z, rx, rz, n=28, sem=0, amp=.08): a = np.arange(n) / n * 2 * math.pi; k = 1 + amp * 2 * fbm(np.cos(a) * 1.3, np.sin(a) * 1.3, sem, 2, 4); return np.stack([x + rx * k * np.cos(a), z + rz * k * np.sin(a)], 1)
def fatia(p, fica):
    """mantém só as faces em que fica(V) é verdadeiro (corta um modelo por um plano)"""
    r = P()
    for ac, (V, A, B, C) in p.d.items():
        k = fica(V); A2 = A[k[A].all(1)] if len(A) else A; B2 = B[k[B].all(1)] if len(B) else B; r = r + P({ac: [V, A2, B2, C]})
    return r
folhagem = _folhas
def corte_mar(c, cor='#1f8a9a', fundo='#06323f', tipo='mar', frente=-3.2, claro='#8fe0d8', bolhas=40, raios=4, sem=0, prof=14):
    """vista metade fora, metade dentro d'água; a linha d'água é z=0; a câmera deve estar um pouco acima de 0"""
    c.pos['nevoa'] = None; n = 120; x = np.linspace(-16, 16, n); v = np.linspace(0, 1, 30) ** 1.3; X, V_ = np.meshgrid(x, v, indexing='ij'); on = .07 * np.sin(x * 1.7 + sem) + .05 * np.sin(x * 3.1 + 1) + .03 * fbm(x * 2, 0, sem, 2, 3); Z = on[:, None] * (1 - V_) - prof * V_
    grade(X, 0 * X + frente, Z, mistv(cor, fundo, V_), 'geleia').poe(); tubo([(a, frente - .02, b) for a, b in zip(x, on)], .028, '#e8fffb', 'nuvem', 6).poe()
    Xb, Zb = np.meshgrid(np.linspace(-60, 60, 8), np.linspace(-40, -.02, 24), indexing='ij'); grade(Xb, 0 * Xb + 34, Zb, mistv(fundo, mistura(cor, claro, .25), suave(-22, 0, Zb)), 'luzf').poe()
    A, B = _leque(frente, 400, 60, 120, 18, 2.6, 1.); grade(A, B, np.interp(A, x, on) * np.exp(-(B - frente) / 3) - .01, cor, tipo).poe(); q = RS(sem + 2)
    for i in range(raios): a = q.uniform(-5, 5); facho((a + 1.4, 4, -.1), (a - 1.2, 3, -9), .25, 1.0, clarear(cor, .5), .10).poe()
    if bolhas: pontos(c, bolhas, ((-4, 4), (frente + .3, 5), (-7, -.4)), (.025, .08), '#e8fffa', 'luzf', sem=sem)
    c.alt = lambda a, b: np.zeros(np.broadcast(a, b).shape)
def silhueta(p, cor='#1b1420', ac='sombra', e=.012):
    """achata um modelo contra um plano y (sombra ou recorte de papel)"""
    q = p.copia().esc(1, e, 1).ac(ac); q.pinta(lambda V, C: lin(cor) * np.ones_like(C)); return q
def carrossel(n=6, r=1.7, h=2.6, c1='carmim', c2='creme', giro=0, bicho=None):
    from bichos import cavalo
    s = cil(r * 1.3, r * 1.3, .16, c1, 'cetim', 60, .02) + cil(r * 1.22, r * 1.22, .05, c2, 'cetim', 60).mv(0, 0, .16) + cil(.32, .28, h, c2, 'cetim', 28).mv(0, 0, .2) + tenda(r * 1.12, .01, c1, c2, .62, 24).esc(1.05, 1.05, .78).mv(0, 0, h + .1) + toro(r * 1.24, .07, 'ouro', 'metal', 60, 8).mv(0, 0, h + .12)
    ks = ['branco', 'rosinha', 'ceu', 'menta', 'amarelo', 'lilas', 'salmao', 'creme']
    for i in range(n): a = math.radians(giro) + i / n * 2 * math.pi; m = cavalo_carrossel(ks[i % 8], ('carmim', 'petroleo', 'violeta')[i % 3]) if bicho is None else bicho(i); s = s + m.esc(.92).rz(math.degrees(a) + 180).mv(math.cos(a) * r, math.sin(a) * r, .2 + .16 * math.sin(i * 2.4))
    return s + soma([esfera(.05, '#ffe6a0', 'luz', 8).mv(math.cos(a) * r * 1.3, math.sin(a) * r * 1.3, h + .12) for a in np.arange(26) / 26 * 2 * math.pi])

def reflexo(c, p, x=0, y=0, z=0, e=1., rz=0, agua=0., cor=None, t=.25, onda=.03, dz=.02):
    """pinta na água o reflexo de p posto em (x,y,z), visto da câmera (serve para a água mostrar outra coisa)"""
    q = p.copia().esc(e).rz(rz).mv(x, y, z); C0 = np.array(c.cde, float); L_ = v3(-.35, -.7, .62); L_ /= np.linalg.norm(L_); q2 = P(); mx = 0; mn = 1e9; D = []
    for v in q.d.values():
        V, A, B, C = v; N = np.zeros_like(V)
        for F in (A, B):
            if len(F): n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); [np.add.at(N, F[:, k], n) for k in range(F.shape[1])]
        N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); v[3] = C * (.42 + .62 * np.clip(N @ L_, 0, 1))[:, None]; W = V.copy(); W[:, 2] = 2 * agua - V[:, 2]; d = np.linalg.norm(W - C0, axis=1); D.append((W, d)); mn, mx = min(mn, d.min()), max(mx, d.max())
    for v, (W, d) in zip(q.d.values(), D):
        s = (C0[2] - agua - dz) / np.maximum(C0[2] - W[:, 2], 1e-6); R = C0 + (W - C0) * s[:, None]; R[:, 0] += onda * np.sin(R[:, 1] * 9 + 2 * np.sin(R[:, 1] * 2.3)) * np.clip((y - R[:, 1]) * .5, 0, 1); R[:, 2] = agua + dz * (1.9 - .9 * (d - mn) / max(mx - mn, 1e-6)); v[0] = R
        if cor is not None: v[3] = v[3] * (1 - t) + lin(cor) * t
    for v in q.d.values(): q2 = q2 + P({'papel': v})
    q2.poe(); return q2
