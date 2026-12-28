# -*- coding: utf-8 -*-
"""Objetos das cartas. Base em z=0 (ou centro em 0 para os que flutuam), frente para -y."""
from nucleo import *
from gente import v3, livro_aberto, chama_, laco, guarda_chuva, balao_festa, florzinha, violino, chave_, regador_
RS = np.random.RandomState

# ---- céu
def lua_cheia(r=1., cor='#f4ecd2', ac='lua_', cra=26, sem=1):
    q = RS(sem); pt = [el((0, 0, 0), r, cor)]
    for i in range(cra):
        n = q.randn(3); n /= np.linalg.norm(n); s = r * q.uniform(.07, .22); pt += [menos(el(n * (r + s * .55), s, cor, r * .03))]; pt += [tinta(el(n * r, s * .9, escurecer(cor, .28), s * .5))]
    return corpo(pt, r * .035, ac)
def lua_crescente(r=1., cor='#f7e3a8', ac='lua_', gorda=.55, rosto=False):
    """C aberto para +x"""
    pt = [el((0, 0, 0), (r, r * .30, r), cor), menos(cp((r * gorda, -r, r * .12), (r * gorda, r, r * .12), r * .82, None, cor, r * .04))]
    if rosto: pt += [cp((-r * .30, -r * .24, r * .10), (-r * .16, -r * .30, -r * .10), r * .06, r * .09, cor, r * .06), tinta(el((-r * .52, -r * .25, r * .16), (r * .07, r * .1, r * .02), 'nogueira', r * .015)), tinta(el((-r * .42, -r * .28, -r * .36), (r * .10, r * .1, r * .018), 'tijolo', r * .015, (0, -20, 0)))]
    return corpo(pt, r * .028, ac)
def sol_(r=.6, cor='#ffc43d', raios=16, rosto=True, ac='aceso'):
    s = corpo([el((0, 0, 0), (r, r * .4, r), cor)] + ([el((0, -r * .40, -r * .04), (r * .10, r * .12, r * .15), cor, r * .1), tinta(el((-r * .34, -r * .34, r * .14), (r * .1, r * .2, r * .035), 'nogueira', r * .02)), tinta(el((r * .34, -r * .34, r * .14), (r * .1, r * .2, r * .035), 'nogueira', r * .02)), tinta(el((0, -r * .36, -r * .38), (r * .26, r * .2, r * .03), 'tijolo', r * .02)),
        tinta(el((-r * .52, -r * .3, -r * .16), r * .16, 'coral', r * .18)), tinta(el((r * .52, -r * .3, -r * .16), r * .16, 'coral', r * .18))] if rosto else []), r * .04, ac)
    for i in range(raios):
        g = i % 2; L_ = r * (.72 if g else .48); w = r * (.13 if g else .17)
        pts = [(-w, 0), (w, 0), (w * .7, L_ * .5), (0, L_), (-w * .7, L_ * .5)] if not g else [(-w, 0), (w, 0), (w * 1.1, L_ * .35), (w * .2, L_ * .7), (w * .1, L_), (-w * .8, L_ * .6), (-w * .5, L_ * .3)]
        s = s + chapa(pts, r * .10, mistura(cor, 'laranja', .35 if g else .1), ac, r * .02).rx(90).mv(0, r * .05, r * 1.08).ry(i * 360 / raios)
    return s
def estrela(r=.4, cor='#ffd866', ac='aceso', p=.45, e=.26): return chapa(estrela2d(r, r * p), r * e, cor, ac, r * .09, seg=3).rx(90).mv(0, r * e / 2, 0)
def planeta(r=.6, cor='coral', c2='creme', anel='creme', incl=20, ac='cetim', faixas=5):
    s = esfera(r, cor, ac, 48); c1, c22 = lin(cor), lin(c2); s.pinta(lambda V, C: c1 + (c22 - c1) * (.5 + .5 * np.sin(V[:, 2] / r * faixas * 2.2 + 1.2 * fbm(V[:, 0] * 2 / r, V[:, 1] * 2 / r, V[:, 2] * 5 / r, 3, 4)))[:, None] * .75)
    if anel is not None: s = s + soma([torno([(a, 0), (a + .001, .012), (b, .012), (b + .001, 0), (a, 0)], k, 'papel', 64) for a, b, k in ((r * 1.35, r * 1.62, anel), (r * 1.68, r * 1.95, mistura(anel, cor, .4)), (r * 2.0, r * 2.08, anel))])
    return s.ry(incl).rx(12)
def terra_(r=.6, mar='#2f7fb8', solo='#6fa653', ac='cetim', sem=3):
    s = esfera(r, mar, ac, 90, 45); a, b = lin(mar), lin(solo)
    def f(V, C): n = fbm(V[:, 0] * 1.7 / r, V[:, 1] * 1.7 / r, V[:, 2] * 1.7 / r, 4, sem); q = np.clip((n - .02) * 14, 0, 1)[:, None]; g = np.clip((np.abs(V[:, 2]) / r - .86) * 12, 0, 1)[:, None]; return (a * (1 - q) + b * q) * (1 - g) + lin('neve') * g
    s.pinta(f); return s.deforma(lambda V: V * (1 + .025 * np.clip(fbm(V[:, 0] * 1.7 / r, V[:, 1] * 1.7 / r, V[:, 2] * 1.7 / r, 4, sem) * 14, 0, 1))[:, None])
def nuvem(w=2., cor='#fff8f2', sem=1, ac='nuvem', achat=.55, n=16, res=None):
    q = RS(sem); pt = []
    for i in range(n):
        t = (i + .5) / n * 2 - 1; e = 1 - abs(t) ** 1.7; r = w * (.10 + .17 * e) * q.uniform(.75, 1.2); pt += [el((t * w * .42, q.uniform(-.12, .12) * w * e, r * .55 + q.uniform(0, .16) * w * e), (r, r * .9, r * .88), cor, w * .035)]
    for i in range(n * 3):
        b = pt[q.randint(n)]; c0 = np.array(b[4][9:12]); r0 = b[4][12]; d = q.randn(3); d[2] = abs(d[2]) * .9; d /= np.linalg.norm(d); r = r0 * q.uniform(.28, .5); pt += [el(c0 + d * r0 * .85, r, cor, w * .02)]
    pt += [corta(bx((0, 0, w), (w, w, w * 1.02), cor, w * .06))]
    return corpo(pt, res or w * .016, ac)
def arco_iris(R=3., e=.09, ac='aceso', cs=('#e2574c', '#f0913e', '#f5d251', '#6fb668', '#4f94cf', '#7b62b8'), arco=180):
    return soma([toro(R - i * e * 1.9, e, k, ac, 72, 10, arco).rx(90) for i, k in enumerate(cs)])

# ---- portas, casas, torres
def porta(cor='carmim', ang=70, moldura='creme', luz='#ffe9a8', w=.9, h=1.9, arco=False, forca='luzf'):
    """folha gira na dobradiça da esquerda; luz = cor do lado de lá (None = vazio)"""
    m = .10; s = soma([caixa(m, .16, h + m, moldura, 'cetim', .012).mv(x, 0, 0) for x in (-w / 2 - m / 2, w / 2 + m / 2)]) + caixa(w + 3.0 * m, .20, m * 1.1, moldura, 'cetim', .015).mv(0, 0, h + m * .9) + caixa(w + 3.6 * m, .24, m * .35, moldura, 'cetim', .01).mv(0, 0, h + m * 1.95) + caixa(w + 2.6 * m, .3, .05, 'pedra', 'pedra').mv(0, 0, -.0)
    f = caixa(w, .055, h, cor, 'cetim', .008)
    for x in (-.24, .24):
        for z, a in ((.14, .62), (.88, .46), (1.45, .32)): f = f + caixa(w * .36, .075, a * h / 1.9, escurecer(cor, .18), 'cetim', .02).mv(x * w, 0, z * h / 1.9) + caixa(w * .28, .092, (a - .08) * h / 1.9, clarear(cor, .06), 'cetim', .02).mv(x * w, 0, (z + .04) * h / 1.9)
    f = f + soma([esfera(.038, 'ouro', 'metal', 14).mv(w * .42, y, h * .47) for y in (-.065, .065)])
    s = s + f.mv(w / 2, 0, .04).rz(ang).mv(-w / 2, -.03, 0)
    if luz is not None: s = s + caixa(w * .99, .006, h, luz, forca, .001).mv(0, .05, .04)
    return s
def janela(w=.6, h=.8, cor='creme', luz='janela', ac='luzf', cruz=True, veneziana=None):
    s = caixa(w, .01, h, luz, ac, .001).mv(0, .02, 0) + soma([caixa(.05, .09, h + .08, cor, 'cetim', .008).mv(x, 0, -.04) for x in (-w / 2, w / 2)]) + soma([caixa(w + .1, .1, .05, cor, 'cetim', .008).mv(0, 0, z) for z in (-.04, h)]) + caixa(w + .2, .17, .035, cor, 'cetim', .008).mv(0, -.03, -.07)
    if cruz: s = s + caixa(.028, .05, h, cor, 'cetim', .004) + caixa(w, .05, .028, cor, 'cetim', .004).mv(0, 0, h * .55)
    if veneziana is not None:
        for sg in (-1, 1):
            v = caixa(w * .48, .03, h, veneziana, 'cetim', .005) + soma([caixa(w * .38, .045, .03, escurecer(veneziana, .2), 'cetim', .004).mv(0, 0, z) for z in np.arange(.08, h - .06, .085)]); s = s + v.mv(sg * w * .24, 0, 0).rz(sg * -18).mv(sg * (w / 2 + .02), -.03, 0)
    return s
def telhado(w, d, h, cor='tijolo', beira=.12):
    """duas águas, cumeeira ao longo de y; com fiadas de telhas"""
    a = math.atan2(h, w / 2); L_ = (w / 2 + beira) / math.cos(a); q = RS(3); n = max(4, int(L_ / .13)); lar = d + 2 * beira; m = max(4, int(lar / .14)); s = P()
    for sg in (-1, 1):
        T = [((j + .5 - m / 2) * lar / m + (.03 if i % 2 else 0), (i + .5) * L_ / n - L_, .012 * (i % 2) + q.uniform(0, .006), 1, q.uniform(-2, 2), -5) for i in range(n) for j in range(m)]
        ag = replica(caixa(lar / m * .97, L_ / n * 1.4, .025, cor, 'fosco', .008), T, .22, q) + caixa(lar, L_, .02, escurecer(cor, .35), 'fosco', .004).mv(0, -L_ / 2, -.025)
        s = s + ag.rz(90 * sg).ry(math.degrees(a) * sg).mv(0, 0, h + .015)
    s = s + chapa([(-w / 2, 0), (w / 2, 0), (0, h)], d, clarear('bege', .1), 'fosco').rx(90).mv(0, d / 2, 0)
    return s + tubo([(0, -d / 2 - beira, h + .04), (0, d / 2 + beira, h + .04)], .035, escurecer(cor, .2), n=8)

def casa(cor='creme', tel='tijolo', w=1.2, d=1.1, h=1., ht=.8, porta_='mogno', acesa=True, chamine=True, andares=1, madeira=None, sem=0):
    q = RS(sem); H_ = h * andares; s = caixa(w, d, H_, cor, 'fosco', .015); lz = ('janela', 'luzf') if acesa else ('#31465c', 'polido')
    s = s + telhado(w, d, ht, tel).mv(0, 0, H_)
    s = s + caixa(w * .26, .06, h * .62, porta_, 'cetim', .01).mv(-w * .2, -d / 2, 0) + esfera(.018, 'ouro', 'metal', 8).mv(-w * .11, -d / 2 - .04, h * .3) + caixa(w * .34, .16, .04, 'pedra', 'pedra').mv(-w * .2, -d / 2 - .06, 0)
    for a in range(andares):
        z = a * h + h * .32
        s = s + janela(w * .24, h * .38, 'branco', *lz).mv(w * .22, -d / 2 - .0, z) + (janela(w * .24, h * .38, 'branco', *lz).mv(-w * .2, -d / 2, z) if a else P())
        for sg in (-1, 1): s = s + soma([janela(d * .24, h * .38, 'branco', *lz).rz(90 * sg).mv(sg * w / 2, y * d, z) for y in (-.22, .22)])
    s = s + janela(w * .16, ht * .28, 'branco', *lz, cruz=True).mv(0, -d / 2 - .01, H_ + ht * .22)
    if madeira: s = s + soma([caixa(.05, .05, H_, madeira, 'madeira', .006).mv(x * w / 2, y * d / 2, 0) for x in (-1, 1) for y in (-1, 1)]) + soma([caixa(w + .04, .05, .05, madeira, 'madeira', .006).mv(0, -d / 2, z) for z in (h * k for k in range(1, andares + 1))])
    if chamine: s = s + caixa(.17, .17, ht * .85, 'tijolo', 'pedra', .01).mv(w * .27, d * .15, H_ + ht * .38) + caixa(.22, .22, .05, 'pedra', 'pedra', .01).mv(w * .27, d * .15, H_ + ht * 1.2)
    s.topo = v3(w * .27, d * .15, H_ + ht * 1.27); return s
def predio(rnd, w=1., d=1., h=2., cor=None, tel=None, acesa=.6):
    cor = cor if cor is not None else ['creme', 'coral', 'mostarda', 'ceu', 'salmao', 'menta', 'bege', 'tijolo', 'lilas'][rnd.randint(9)]; tel = tel or ['tijolo', 'chumbo', 'petroleo', 'ferrugem', 'vinho'][rnd.randint(5)]
    s = caixa(w, d, h, cor, 'fosco', .01); nx = max(1, int(w / .32)); nz = max(1, int(h / .5)); L1 = []; L0 = []
    for sd in range(4):
        W_ = w if sd % 2 == 0 else d; D_ = d if sd % 2 == 0 else w; nx = max(1, int(W_ / .32))
        for i in range(nx):
            for j in range(nz): (L1 if rnd.rand() < acesa else L0).append(((i + .5 - nx / 2) * W_ / nx, -D_ / 2, (j + .32) * h / nz, 1, 0, sd))
    for L_, (k, a) in ((L1, ('janela', 'luzf')), (L0, ('#2c3f55', 'polido'))):
        for sd in range(4):
            t = [x[:5] for x in L_ if x[5] == sd]
            if t: s = s + replica(caixa(.13, .02, .22, k, a, .002) + caixa(.18, .015, .27, 'branco', 'fosco', .002).mv(0, .004, -.025), t, .1, rnd).rz(sd * 90)
    t = rnd.rand()
    if t < .7: s = s + telhado(w, d, w * rnd.uniform(.45, .8), tel, .06).mv(0, 0, h)
    else: s = s + torno([(w * .72, 0), (w * .74, .03), (w * .4, w * .6), (0, w * 1.3)], tel, 'fosco', 4, ang=10).rz(45).mv(0, 0, h)
    return s
def torre(h=3., r=.55, cor='pedra', tel='petroleo', tipo='cone', luz=True, sem=0):
    s = torno([(r * 1.12, 0), (r, h * .06), (r * .94, h * .92), (r * 1.18, h), (r * 1.2, h * 1.02), (r * 1.2, h * 1.10), (r * 1.02, h * 1.10), (r * 1.02, h * 1.04), (0, h * 1.04)], cor, 'pedra', 40)
    q = RS(sem); n = 14; T = []
    for j in range(int(h / .14)):
        z = j * .14 + .02; 
        if z < h * .9: T += [(math.cos(a) * r * 1.0, math.sin(a) * r * 1.0, z, 1, math.degrees(a) + 90) for a in [(i + .5 * (j % 2) + q.uniform(-.05, .05)) / n * 2 * math.pi for i in range(n)] if q.rand() < .5]
    s = s + replica(caixa(2 * math.pi * r / n * .82, .05, .115, clarear(cor, .06), 'pedra', .02), T, .22, q)
    s = s + soma([caixa(r * .42, .12, h * .06, cor, 'pedra', .01).mv(0, -r * 1.11, h * 1.10).rz(a) for a in range(0, 360, 36)])
    lz = ('janela', 'luzf') if luz else ('preto', 'fosco'); arc = lambda w, a: [(-w, 0), (w, 0), (w, a * .6)] + [(w * math.cos(t), a * .6 + w * math.sin(t) * 1.2) for t in np.linspace(.2, math.pi - .2, 7)] + [(-w, a * .6)]
    for z, g in ((.40, 10), (.66, -35), (.66, 60), (.22, 50)): s = s + (chapa(arc(r * .15, r * .5), .1, *lz).rx(90) + chapa(arc(r * .22, r * .56), .06, clarear(cor, .15), 'pedra').rx(90).mv(0, .012, -.03)).mv(0, -r * .92, h * z).rz(g)
    s = s + (chapa(arc(r * .32, r * 1.0), .1, 'mogno', 'madeira').rx(90) + chapa(arc(r * .42, r * 1.1), .07, clarear(cor, .15), 'pedra').rx(90).mv(0, .012, 0)).mv(0, -r * 1.0, 0)
    if tipo == 'cone': s = s + torno([(r * 1.35, h * 1.16), (r * 1.38, h * 1.17), (r * .75, h * 1.17 + r * 1.3), (r * .32, h * 1.17 + r * 2.4), (0, h * 1.17 + r * 3.3)], tel, 'fosco', 36, ang=60) + cil(r * 1.0, r * 1.0, h * .08, cor, 'pedra').mv(0, 0, h * 1.08) + tubo([(0, 0, h * 1.17 + r * 3.2), (0, 0, h * 1.17 + r * 4.1)], .012, 'carvao', 'metal') + chapa([(0, 0), (.42, .08), (.36, .15), (.44, .24), (0, .30)], .012, 'carmim', 'pano').rx(90).mv(0, 0, h * 1.17 + r * 3.45)
    s.topo = v3(0, 0, h * 1.10); return s
def farol(h=4., cor='branco', c2='carmim', luz=True):
    f = lambda t: .52 - .20 * t; n = 6; s = P()
    for i in range(n): a, b = i / n, (i + 1) / n; s = s + torno([(f(a), a * h), (f(b), b * h)], c2 if i % 2 else cor, 'fosco', 44)
    s = s + cil(.62, .56, .16, 'pedra', 'pedra', b=.02) + torno([(f(1), h), (.46, h + .05), (.48, h + .06), (.48, h + .11), (0, h + .11)], 'carvao', 'fosco') + soma([tubo([(math.cos(a) * .45, math.sin(a) * .45, h + .1), (math.cos(a) * .45, math.sin(a) * .45, h + .32)], .010, 'carvao', n=5) for a in np.arange(16) * math.pi / 8]) + toro(.45, .012, 'carvao', n=40, m=6).mv(0, 0, h + .32) + toro(.45, .008, 'carvao', n=40, m=6).mv(0, 0, h + .21)
    s = s + cil(.23, .23, .46, '#fff0b0', 'luzF' if luz else 'vidro').mv(0, 0, h + .16) + soma([caixa(.03, .03, .46, 'carvao').mv(.27 * math.cos(a), .27 * math.sin(a), h + .14) for a in np.arange(8) * math.pi / 4]) + torno([(.38, h + .60), (.39, h + .63), (.30, h + .78), (.12, h + .92), (0, h + .95)], c2, 'cetim', ang=50) + esfera(.06, 'ouro', 'metal', 12).mv(0, 0, h + 1.0)
    s = s + soma([(caixa(.15, .06, .26, 'janela', 'luzf', .003) + caixa(.21, .05, .32, 'creme', b=.004).mv(0, .012, -.03)).mv(0, -f(z) + .0, z * h).rz(g) for z, g in ((.25, 15), (.5, -20), (.75, 25))]) + caixa(.32, .1, .6, 'mogno', 'madeira', .02).mv(0, -.50, .1)
    s.luz = v3(0, 0, h + .38); return s
def facho(de, para, r0=.15, r1=1.6, cor='#fff0b8', forca=.10):
    """cone de luz no ar"""
    d = np.array(para, float) - np.array(de, float); L_ = np.linalg.norm(d); from_ = np.array([0, 0, 1.]); u = d / L_
    ax = np.cross(from_, u); c_ = np.dot(from_, u); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); M = np.eye(3) + K + K @ K / (1 + c_ + 1e-9)
    s = P(); t = np.linspace(0, 1, 14); ph = np.linspace(0, 2 * math.pi, 41); T_, PH = np.meshgrid(t, ph, indexing='ij')
    for k in (1., .72, .45): R_ = (r0 + (r1 - r0) * T_) * k; C = lin(cor) * forca * ((1 - T_) ** 1.5)[..., None]; s = s + grade(R_ * np.cos(PH), R_ * np.sin(PH), T_ * L_, C, 'veu')
    return s.mat(M).mv(*de)

# ---- voar e navegar
def balao_ar(c1='coral', c2='creme', r=1., gomos=16, cesto=True, c3=None):
    """envelope com base em z=0 do cesto"""
    t = np.linspace(0, 1, 30); an = t * math.pi * .93; z = -np.cos(an); R_ = np.sin(an) ** .9 * (1 - .20 * (1 - t) ** 1.2); z = np.where(z < 0, z * 1.28, z * .95); z0 = 1.0 * r
    R_ = R_ * r; R_[0] = r * .20; zz = z * r; ph = np.linspace(0, 2 * math.pi, gomos * 6 + 1); T_, PH = np.meshgrid(R_, ph, indexing='ij'); ZZ = np.repeat(zz[:, None], len(ph), 1); on = 1 + .028 * np.abs(np.sin(PH * gomos / 2)) * np.minimum(1, T_ / r * 2)
    g = np.floor(PH / (2 * math.pi) * gomos + 1e-6).astype(int); A, B = lin(c1), lin(c2); C = np.where((g % 2 == 0)[..., None], A, B)
    if c3 is not None: C = np.where((np.abs(zz / r) < .14)[:, None, None], lin(c3), C)
    s = grade(T_ * on * np.cos(PH), T_ * on * np.sin(PH), ZZ, C, 'pano').mv(0, 0, r * 2.05)
    zb = r * (2.05 - 1.28)
    if cesto:
        s = s + torno([(.0, 0), (.17 * r, 0), (.20 * r, .28 * r), (.215 * r, .29 * r), (.215 * r, .32 * r), (.185 * r, .32 * r), (.16 * r, .05 * r), (0, .05 * r)], 'palha', 'madeira', 24) + soma([toro(.188 * r + .010 * k * r, .010 * r, 'madeira', 'madeira', 28, 6).mv(0, 0, (.06 + .07 * k) * r) for k in range(4)])
        s = s + soma([tubo([(math.cos(a) * .2 * r, math.sin(a) * .2 * r, .3 * r), (math.cos(a) * .205 * r, math.sin(a) * .205 * r, zb + .02 * r)], .007 * r, 'nogueira', n=5) for a in np.arange(8) * math.pi / 4]) + chama_(.16 * r).mv(0, 0, zb - .12 * r)
    return s
def barco_papel(cor='#fbf7ee', ac='papel', e=1., cb=None):
    """barquinho dobrado, ~2 de comprimento em x"""
    L_, h, w, m = 1.0, .42, .34, .78; c2 = ou(cb, cor)
    def t3(a, b, c_, k): V = np.array([a, b, c_], float); return P.nova(V, [[0, 1, 2]], None, k, ac) + P.nova(V + 1e-4, [[2, 1, 0]], None, k, ac)
    s = P()
    for sg in (-1, 1):
        A, B, C_, D = (-L_, 0, h), (L_, 0, h), (.52, sg * .0, 0), (-.52, 0, 0); M1 = (0, sg * w, h * .92); 
        s = s + t3(A, M1, D, cor) + t3(M1, C_, D, cor) + t3(M1, B, C_, cor)
        s = s + t3((-.46, sg * .05, h * .5), (.46, sg * .05, h * .5), (0, 0, h + m), mistura(c2, 'cinza', .06))
    return s.esc(e)
def aviao_papel(cor='#fbf7ee', ac='papel'):
    """bico em -y"""
    def t3(*q, k=cor): V = np.array(q, float); return P.nova(V, [[0, 1, 2]], None, k, ac) + P.nova(V - np.array([0, 0, 2e-4]), [[2, 1, 0]], None, k, ac)
    n, f = (0, -.62, .0), .42; s = P()
    for sg in (-1, 1): s = s + t3(n, (sg * .40, f, .10), (sg * .045, f, .02)) + t3(n, (sg * .045, f, .02), (0, f, -.17), k=escurecer(cor, .10))
    return s
def pipa(c1='carmim', c2='amarelo', rabo=2.2, h=1.1, sem=0, laços=6):
    a, b, c_, d, o = (0, 0, h * .55), (h * .42, 0, h * .12), (0, 0, -h * .5), (-h * .42, 0, h * .12), (0, -.03, h * .12); s = P()
    for p, q, k in ((a, b, c1), (b, c_, c2), (c_, d, c1), (d, a, c2)): s = s + P.nova([p, q, o], [[0, 1, 2]], None, k, 'papel') + P.nova(np.array([p, q, o]) + [0, 2e-3, 0], [[2, 1, 0]], None, k, 'papel')
    s = s + tubo([a, c_], .010, 'madeira', n=6).mv(0, -.035, 0) + tubo([d, b], .009, 'madeira', n=6).mv(0, -.033, 0)
    t = np.linspace(0, 1, 40); q = RS(sem); f = q.uniform(0, 6); X = .16 * np.sin(t * 7 + f) * t; pts = np.stack([X, .0 * t, -h * .5 - t * rabo], 1); s = s + tubo(pts, .006, 'creme', n=5)
    for i in range(laços): j = int((i + 1) / laços * 38); s = s + soma([chapa([(0, 0), (sg * .12, .06), (sg * .12, -.06)], .008, [c1, c2, 'turquesa'][i % 3], 'papel').rx(90) for sg in (-1, 1)]).ry(q.uniform(-30, 30)).mv(*pts[j])
    s.linha = v3(0, -.03, .1); return s
def bote(cor='#7a4a2c', c2='creme', L_=1.2, w=.42, h=.34):
    """bote a remo, comprimento em y"""
    y = np.linspace(-1, 1, 25); a = np.linspace(-1, 1, 15); Y, A = np.meshgrid(y, a, indexing='ij'); W_ = w * (1 - np.abs(Y) ** 2.6) ** .8 + .004; Z0 = .14 * np.abs(Y) ** 2.5; Zt = h + .14 * np.abs(Y) ** 2.2; X = W_ * np.sign(A) * np.abs(A) ** .8; Z = Z0 + (Zt - Z0) * np.abs(A) ** 2.6
    C = np.where((np.abs(A) > .86)[..., None], lin(c2), lin(cor)); s = grade(X, Y * L_, Z, C, 'madeira') + grade(X * .93, Y * L_ * .97, Z + .025, lin(cor) * 1.15, 'madeira')
    for sg in (-1, 1): s = s + tubo(np.stack([sg * W_[:, 0] * -1 * 1.0, y * L_, Zt[:, 0]], 1), .022, c2, 'cetim', 8)
    return s + soma([caixa(w * 1.72 * k, .18, .035, 'madeira', 'madeira').mv(0, yy * L_, h * .62) for yy, k in ((0, 1), (.45, .88), (-.45, .88))])
def remo(L_=1.5): return tubo([(0, 0, 0), (0, 0, L_)], .018, 'madeira', 'madeira', 8) + chapa(curva([(-.02, 0), (-.075, -.12), (-.07, -.34), (0, -.40), (.07, -.34), (.075, -.12), (.02, 0)], 4, True), .02, 'madeira', 'madeira', .006).rx(90).mv(0, .01, 0)
def veleiro(casco='mogno', vela='creme', c2='carmim', listras=False):
    """barco a vela, comprimento em x ~2.6, linha d'água z=.15"""
    s = bote(casco, 'creme', 1.3, .42, .46).rz(90); s = s + caixa(2.0, .62, .03, 'madeira', 'madeira').mv(0, 0, .36) + caixa(.6, .42, .24, 'creme', 'cetim', .03).mv(.5, 0, .38) + soma([cil(.05, .05, .02, 'janela', 'luzf', 14).rx(90).mv(x, -.21, .52) for x in (.36, .52, .68)])
    s = s + tubo([(-.1, 0, .3), (-.1, 0, 3.0)], [.035, .018], 'nogueira', 'madeira', 10)
    def velaf(pts, cor, inch=.22):
        A, B, C_ = [np.array(p, float) for p in pts]; n = 14; u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing='ij'); Q = A[None, None] * (1 - u)[..., None] + (B[None, None] * (1 - v)[..., None] + C_[None, None] * v[..., None]) * u[..., None]; bo = inch * 4 * u * (1 - u * .9) * v * (1 - v) * 1.6
        k = np.where((np.floor((Q[..., 2]) * 3.2).astype(int) % 2 == 0)[..., None], lin(cor), lin(c2)) if listras else lin(cor)
        return grade(Q[..., 0], Q[..., 1] - bo, Q[..., 2], k, 'pano')
    s = s + velaf([(-.06, 0, 2.9), (-.02, 0, .72), (1.15, 0, .74)], vela) + velaf([(-.16, 0, 2.7), (-.22, 0, .75), (-1.18, 0, .62)], vela, .16) + tubo([(-.1, 0, .70), (1.2, 0, .70)], .018, 'nogueira', n=8) + chapa([(0, 0), (.36, .08), (.3, .13), (.36, .2), (0, .24)], .01, c2, 'pano').rx(90).mv(-.1, 0, 2.95)
    return s
def navio(casco='nogueira', vela='creme', c2='mostarda'):
    """galeão pequeno, comprimento em x ~3.4"""
    y = np.linspace(-1, 1, 33); a = np.linspace(-1, 1, 17); Y, A = np.meshgrid(y, a, indexing='ij'); W_ = .46 * np.where(Y < 0, (1 - np.abs(Y) ** 2.4) ** .7, (1 - .35 * Y ** 2)); Zt = .75 + .42 * np.clip(Y, 0, 1) ** 1.6 + .25 * np.clip(-Y, 0, 1) ** 2; Z = Zt * np.abs(A) ** 2.2 + .10 * np.abs(Y) ** 3; X = W_ * np.sign(A) * np.abs(A) ** .7
    C = np.where(((np.abs(A) > .80) & (np.abs(A) < .9))[..., None], lin(c2), lin(casco)); s = grade(X, Y * 1.6, Z, C, 'madeira') + grade(X[-1:] * np.array([[1], [0]]), np.full((2, 17), 1.6), np.repeat(Z[-1:], 2, 0), casco, 'madeira') + grade(X * .94, Y * 1.57, np.minimum(Z + .03, Zt), 'madeira', 'madeira')
    s = s + soma([caixa(.10, .02, .14, 'janela', 'luzf').mv(x, 1.60, .78) for x in (-.22, 0, .22)]) + soma([cil(.035, .035, .03, 'preto', n=12).ry(90 * sg).mv(sg * .425, yy, .47) for sg in (-1, 1) for yy in (-.5, -.15, .2, .55)]) + tubo([(0, -1.5, .92), (0, -2.35, 1.35)], [.035, .015], 'nogueira', 'madeira')
    for yy, h, k in ((-.75, 2.3, .8), (.05, 2.9, 1.), (.95, 2.1, .7)):
        s = s + tubo([(0, yy, .3), (0, yy, .6 + h)], [.04, .02], 'nogueira', 'madeira')
        for i, (z, w) in enumerate(((.95, 1.35), (1.75, 1.1), (2.35, .8))):
            if z > h - .25: continue
            hh = .68 if i < 2 else .45; u, v = np.meshgrid(np.linspace(-1, 1, 13), np.linspace(0, 1, 11), indexing='ij'); w1 = w * k; X_ = u * w1 / 2 * (1 - .10 * v); Yy = yy - .06 - .24 * np.sin(v * math.pi * .85) * (1 - .5 * u ** 2); s = s + grade(X_, Yy, z + v * hh * (1 - .06 * u ** 2), vela, 'pano') + tubo([(-w1 / 2 - .05, yy - .04, z + hh), (w1 / 2 + .05, yy - .04, z + hh)], .017, 'nogueira', n=6)
        s = s + chapa([(0, 0), (.30, .06), (.24, .11), (.32, .18), (0, .2)], .01, 'carmim', 'pano').rz(0).rx(90).rz(90).mv(0, yy, .58 + h)
    return s.rz(90)
def submarino(cor='amarelo', c2='bronze'):
    """comprimento em x ~2.4, centro em 0, proa em -x"""
    s = esfera((1.1, .46, .48), cor, 'polido', 48) + corpo([bx((.05, 0, .52), (.32, .18, .22), cor, r=.12)], .03, 'polido') + tubo([(.15, 0, .7), (.15, 0, 1.05), (.02, 0, 1.08)], .035, c2, 'metal', 10, liso=5) + toro(.46, .025, c2, 'metal', 40, 8).ry(90).mv(-.35, 0, 0).esc(1, .93, .97) + toro(.44, .025, c2, 'metal', 40, 8).ry(90).mv(.45, 0, 0).esc(1, .93, .97)
    for x, y in ((-.62, -.355), (-.15, -.445), (.25, -.44)):
        s = s + (cil(.13, .13, .04, '#fff0b0', 'luzf', 24).rx(90) + toro(.135, .030, c2, 'metal', 28, 8).rx(90).mv(0, -.03, 0) + soma([esfera(.012, c2, 'metal', 6).mv(.135 * math.cos(a), -.06, .135 * math.sin(a)) for a in np.arange(8) * math.pi / 4])).rz(-22 if x < -.5 else 0).mv(x, y, .06)
    s = s + soma([chapa(curva([(0, 0), (.30, .22), (.42, .16), (.32, 0), (.42, -.16), (.30, -.22)], 4, True), .03, c2, 'metal', .008).rx(90).mv(.95, .015, 0)]) + soma([chapa(curva([(0, 0), (.05, .16), (0, .24), (-.05, .16)], 4, True), .02, c2, 'metal', .005).rx(90).ry(a).rz(90).mv(1.32, 0, 0) for a in (0, 90, 180, 270)]) + esfera(.05, c2, 'metal', 12).mv(1.33, 0, 0)
    return s + soma([esfera(.018, c2, 'metal', 8).mv(x, -.46 * math.sqrt(max(0, 1 - (x / 1.1) ** 2 - .1)), .16 - .0) for x in np.linspace(-.8, .8, 9)])
def foguete(cor='branco', c2='carmim', fogo=True):
    """base das aletas em z=0, 2.6 de altura"""
    s = torno([(0, .28), (.26, .30), (.36, .7), (.40, 1.2), (.35, 1.75)], cor, 'cetim', 40) + torno([(.35, 1.75), (.24, 2.15), (.10, 2.42), (0, 2.52)], c2, 'cetim', 40) + torno([(.372, .82), (.384, .92)], c2, 'cetim', 40).esc(1.006, 1.006, 1) + tubo([(0, 0, 2.5), (0, 0, 2.72)], .012, 'prata', 'metal') + esfera(.03, 'ouro', 'metal', 10).mv(0, 0, 2.73)
    s = s + soma([chapa(curva([(.24, .95), (.46, .72), (.66, .30), (.70, .0), (.52, .16), (.24, .36)], 5, True), .05, c2, 'cetim', .015).rx(90).mv(0, .025, 0).rz(a) for a in (-20, 100, 220)]) + torno([(.0, .20), (.18, .16), (.20, .16), (.16, .30)], 'chumbo', 'metal')
    s = s + (cil(.15, .15, .03, '#9fd6e8', 'polido', 28).rx(90) + toro(.155, .032, 'latao', 'metal', 30, 8).rx(90).mv(0, -.02, 0)).mv(0, -.375, 1.42) + (cil(.08, .08, .03, '#9fd6e8', 'polido', 22).rx(90) + toro(.085, .022, 'latao', 'metal', 24, 8).rx(90).mv(0, -.02, 0)).mv(0, -.385, 1.06)
    if fogo: s = s + chama_(.9).rx(180).mv(0, 0, .24)
    return s
def ancora(cor='chumbo', ac='metalv'):
    """2 de altura"""
    s = toro(.17, .045, cor, ac, 28, 10).rx(90).mv(0, 0, 1.82) + tubo([(0, 0, .12), (0, 0, 1.68)], [.095, .065], cor, ac, 14) + tubo([(-.48, 0, 1.38), (.48, 0, 1.38)], .05, cor, ac, 12) + soma([esfera(.075, cor, ac, 12).mv(x, 0, 1.38) for x in (-.5, .5)])
    a = np.linspace(-1.12, 1.12, 24); pts = np.stack([np.sin(a) * .82, 0 * a, .92 - np.cos(a) * .84], 1); s = s + tubo(pts, [.05, .09, .05], cor, ac, 12)
    for sg in (-1, 1): s = s + chapa([(-.17, 0), (.17, 0), (0, .36)], .06, cor, ac, .015).rx(90).mv(0, .03, 0).ry(sg * 38).mv(sg * .72, 0, .48)
    return s
def ponte_arco(L_=4., w=1., h=1.1, cor='pedra', ac='pedra', vao=.72):
    """ponte de pedra ao longo de x"""
    x = np.linspace(-L_ / 2, L_ / 2, 41); topo = h * (1 - (x / (L_ / 2)) ** 2) * .55 + .45 * h; b = vao * L_ / 2; k = np.linspace(math.pi, 0, 25); cont = [(-L_ / 2, 0), (-b, 0)] + [(b * math.cos(t), h * .72 * math.sin(t)) for t in k[1:-1]] + [(b, 0), (L_ / 2, 0)] + list(zip(x[::-1], topo[::-1]))
    s = chapa(cont, w, cor, ac).rx(90).mv(0, w / 2, 0); q = RS(2)
    for sg in (-1, 1): s = s + chapa(list(zip(x, topo + .02)) + list(zip(x[::-1], topo[::-1] + .26)), .10, cor, ac, .01).rx(90).mv(0, sg * (w / 2 - .02) + .05, 0) + soma([caixa(.20, .13, .06, clarear(cor, .12), ac, .015).mv(xx, sg * (w / 2 - .02), float(np.interp(xx, x, topo)) + .26) for xx in np.linspace(-L_ / 2 + .1, L_ / 2 - .1, int(L_ / .21))])
    T = [((b + .12) * math.cos(t), -w / 2 - .005, (h * .72 + .12) * math.sin(t), 1, 0, 0, 90 - math.degrees(t)) for t in np.linspace(math.pi, 0, 15)]
    s = s + replica(caixa(.20, .06, .26, clarear(cor, .16), ac, .02).mv(0, 0, -.13), T, .2, q)
    s.altura = lambda xx: float(np.interp(xx, x, topo)); return s
def ponte_corda(A, B, n=22, flecha=.6, w=.7):
    A, B = np.array(A, float), np.array(B, float); t = np.linspace(0, 1, n); q = RS(3); c_ = A + (B - A) * t[:, None]; c_[:, 2] -= flecha * 4 * t * (1 - t); d = (B - A) / np.linalg.norm(B - A); lado = np.array([-d[1], d[0], 0]); rz = math.degrees(math.atan2(d[1], d[0]))
    s = soma([caixa(.16, w, .03, varia('madeira', q), 'madeira', .008).ry(-math.degrees(math.atan2(*(np.gradient(c_[:, 2])[i], np.linalg.norm(B - A) / n)))).rz(rz + q.uniform(-4, 4)).mv(*c_[i]) for i in range(n)])
    for sg in (-1, 1): s = s + tubo(c_ + lado * sg * w * .5, .016, 'palha', n=6) + tubo(c_ + lado * sg * w * .52 + v3(0, 0, .55), .020, 'palha', n=6) + soma([tubo([c_[i] + lado * sg * w * .5, c_[i] + lado * sg * w * .52 + v3(0, 0, .55)], .008, 'palha', n=5) for i in range(0, n, 2)])
    s.c = c_; return s
def locomotiva(cor='carmim', c2='carvao', c3='ouro'):
    """frente em -x, trilho em z=0, comprimento ~2.4"""
    s = cil(.36, .36, 1.35, cor, 'cetim', 36, .02).ry(90).mv(-.95, 0, .78) + soma([toro(.362, .018, c3, 'metal', 40, 8).ry(90).mv(x, 0, .78) for x in (-.9, -.5, -.1, .3)]) + caixa(.8, .82, .95, cor, 'cetim', .03).mv(.75, 0, .42) + caixa(.96, .96, .07, c2, 'cetim', .02).mv(.75, 0, 1.40) + caixa(2.2, .62, .2, c2, 'cetim', .02).mv(.05, 0, .28)
    s = s + torno([(.12, 0), (.11, .28), (.20, .46), (.21, .50), (.0, .50)], c2, 'cetim').mv(-.68, 0, 1.08) + torno([(.13, 0), (.13, .14), (.08, .22), (0, .24)], c3, 'metal').mv(-.25, 0, 1.10) + cil(.30, .30, .05, c2, 'cetim', 32, .01).ry(-90).mv(-.95, 0, .78) + cil(.09, .10, .12, '#fff0b0', 'luzF', 20).ry(-90).mv(-.96, 0, 1.12) + toro(.10, .018, c3, 'metal', 20, 6).ry(90).mv(-1.08, 0, 1.12)
    s = s + janela(.34, .36, c3, 'janela', 'luzf', False).mv(.75, -.42, .86) + janela(.34, .36, c3, 'janela', 'luzf', False).rz(180).mv(.75, .42, .86) + chapa([(0, 0), (.36, 0), (0, .30)], .74, c2, 'cetim').rx(90).mv(0, .37, 0).mat(np.diag([-1., 1, 1])).mv(-1.0, 0, .06)
    s = s + soma([roda_(r, c2, c3).mv(x, y, r) for x, r in ((-.72, .2), (-.28, .2), (.28, .30), (.92, .30)) for y in (-.36, .36)]) + soma([caixa(.72, .03, .05, 'prata', 'metal').mv(.6, y, .28) for y in (-.42, .42)])
    s.fumaca = v3(-.68, 0, 1.62); return s
def roda_(r=.25, c1='carvao', c2='ouro', raios=8, e=.06): return toro(r * .88, r * .12, c1, 'metalv', 32, 8).rx(90) + soma([tubo([(0, 0, 0), (r * .85 * math.cos(a), 0, r * .85 * math.sin(a))], r * .05, c2, 'cetim', 6) for a in np.arange(raios) * 2 * math.pi / raios]) + cil(r * .2, r * .2, e, c2, 'cetim', 16).rx(90).mv(0, e / 2, 0)
def vagao(cor='petroleo', c2='creme', L_=2.0, passageiro=True):
    s = caixa(L_, .80, .16, 'carvao', 'cetim', .02).mv(0, 0, .28) + caixa(L_ * .96, .80, .92 if passageiro else .42, cor, 'cetim', .03).mv(0, 0, .42)
    if passageiro: s = s + corpo([bx((0, 0, 1.34), (L_ * .5, .46, .10), 'carvao', r=.09)], .03, 'cetim') + caixa(L_ * .965, .82, .06, c2, 'cetim').mv(0, 0, .74) + soma([janela(.26, .32, c2, 'janela', 'luzf', False).rz(g).mv(x, y, .88) for x in np.arange(-L_ / 2 + .32, L_ / 2 - .1, .44) for y, g in ((-.41, 0), (.41, 180))])
    return s + soma([roda_(.2).mv(x, y, .2) for x in (-L_ * .36, -L_ * .18, L_ * .18, L_ * .36) for y in (-.36, .36)])
def trilhos(pts, w=.72, passo=.32):
    p = np.asarray(pts, float); T_ = np.gradient(p, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; lado = np.stack([-T_[:, 1], T_[:, 0], 0 * T_[:, 0]], 1); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); s = P()
    for sg in (-1, 1): s = s + tubo(p + lado * sg * w / 2 + v3(0, 0, .02), .028, 'cinza', 'metal', 6)
    T = []; q = RS(1)
    for u in np.arange(passo / 2, d[-1], passo): c_ = [np.interp(u, d, p[:, i]) for i in range(3)]; t = [np.interp(u, d, T_[:, i]) for i in range(3)]; T.append((c_[0], c_[1], c_[2] - .045, 1, math.degrees(math.atan2(t[1], t[0])) + q.uniform(-3, 3), 0, -math.degrees(math.asin(np.clip(t[2], -1, 1)))))
    return s + replica(caixa(.13, w * 1.5, .055, 'nogueira', 'madeira', .008), T, .3, q)
def bicicleta(cor='carmim', cesto=True):
    """comprimento em x ~1.7, rodas no chão"""
    r = .33; s = soma([(toro(r, .022, 'carvao', 'fosco', 44, 8) + toro(r - .03, .010, 'prata', 'metal', 44, 6) + soma([tubo([(0, 0, 0), ((r - .03) * math.cos(a), (r - .03) * math.sin(a), 0)], .0025, 'prata', 'metal', 4) for a in np.arange(16) * math.pi / 8]) + cil(.03, .03, .08, 'prata', 'metal', 12).mv(0, 0, -.04)).rx(90).mv(x, 0, r) for x in (-.56, .56)])
    A, B, C_, D, E_ = v3(.56, 0, r), v3(.20, 0, .80), v3(-.02, 0, .30), v3(-.42, 0, .84), v3(-.56, 0, r)
    s = s + soma([tubo(q, .018, cor, 'cetim', 8) for q in ((A, C_), (A, B), (B, C_), (B, D), (C_, D), (D, E_), (D, v3(-.39, 0, .97)))]) + tubo([v3(.20, 0, .78), v3(.24, 0, .92)], .014, 'prata', 'metal') + corpo([el((.30, 0, .94), (.12, .055, .03), 'nogueira'), el((.36, 0, .945), (.07, .09, .035), 'nogueira', .03)], .012, 'polido')
    s = s + tubo([(-.32, -.26, .97), (-.38, -.2, 1.0), (-.38, 0, .97), (-.38, .2, 1.0), (-.32, .26, .97)], .013, 'prata', 'metal', 8, liso=5) + toro(.09, .012, 'prata', 'metal', 24, 6).rx(90).mv(-.02, -.04, .30) + tubo([(-.02, -.05, .30), (.06, -.08, .16)], .010, 'prata', 'metal') + caixa(.09, .06, .02, 'preto').mv(.06, -.11, .15) + tubo([(-.02, -.05, .39), (.56, -.03, .37)], .005, 'chumbo', n=4) + tubo([(-.02, -.05, .21), (.56, -.03, .29)], .005, 'chumbo', n=4)
    if cesto: s = s + torno([(.0, 0), (.09, 0), (.125, .20), (.135, .205), (.12, .205), (.085, .015)], 'palha', 'madeira', 18, ang=60).mv(-.55, 0, .80)
    return s
def globo_neve(r=.8, base='mogno'):
    """bola de vidro com base; o que vai dentro é posto na cena em volta de (0,0,r*.55), raio útil r*.85"""
    s = torno([(0, 0), (r * .92, 0), (r * .95, r * .08), (r * .80, r * .20), (r * .78, r * .42), (r * .72, r * .50), (0, r * .50)], base, 'polido', 48) + toro(r * .77, r * .035, 'ouro', 'metal', 48, 8).mv(0, 0, r * .47)
    a = np.linspace(0, math.pi * .80, 30); s = s + torno([(max(0., r * math.sin(x)), r * 1.28 + r * math.cos(x)) for x in a], '#eaf6fb', 'vidro', 56, ang=170)
    return s + esfera((r * .72, r * .72, r * .16), 'neve', 'neve', 32).mv(0, 0, r * .52)
# ---- mesa, casa e brinquedos
def relogio(r=.8, cor='creme', aro='ouro', h=10, m=10, ac='cetim', romano=False, e=.16):
    s = cil(r * .97, r * .97, e * .8, cor, ac, 64).rx(90).mv(0, e * .4, 0) + toro(r, r * .075, aro, 'metal', 72, 12).rx(90).mv(0, -e * .35, 0) + toro(r * .88, r * .008, 'nogueira', n=64, m=5).rx(90).mv(0, -e * .41, 0)
    for i in range(60):
        g = i % 5 == 0; L_ = r * (.13 if g and i % 15 == 0 else .10 if g else .035); s = s + caixa(r * (.05 if g and i % 15 == 0 else .032 if g else .010), .02, L_, 'carvao', b=.002).mv(0, -e * .42, r * .82 - L_).ry(i * 6)
    ah, am = (h % 12 + m / 60) * 30, m * 6; pt = lambda L_, w: [(-w * .4, -L_ * .16), (w * .4, -L_ * .16), (w * .5, L_ * .55), (w * 1.3, L_ * .68), (0, L_), (-w * 1.3, L_ * .68), (-w * .5, L_ * .55)]
    s = s + chapa(pt(r * .52, r * .06), .025, 'carvao', 'cetim', .004).rx(90).mv(0, -e * .47, 0).ry(ah) + chapa(pt(r * .76, r * .042), .025, 'carvao', 'cetim', .004).rx(90).mv(0, -e * .62, 0).ry(am) + esfera(r * .055, aro, 'metal', 14).mv(0, -e * .72, 0)
    return s
def relogio_bolso(r=.6, **k): return relogio(r, **k) + cil(r * .09, r * .08, r * .14, 'ouro', 'metal').mv(0, 0, r * 1.03) + toro(r * .14, r * .03, 'ouro', 'metal', 24, 8).rx(90).mv(0, 0, r * 1.28)
def corrente(pts, r=.05, cor='ouro'):
    p = np.asarray(pts, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); n = int(d[-1] / (r * 1.7)); el_ = toro(r * .55, r * .17, cor, 'metal', 14, 6).esc(1.5, 1, 1); s = []
    for i in range(n):
        u = (i + .5) / n * d[-1]; c_ = v3(*[np.interp(u, d, p[:, k]) for k in range(3)]); c2 = v3(*[np.interp(u + .01, d, p[:, k]) for k in range(3)]); t = (c2 - c_) / (np.linalg.norm(c2 - c_) + 1e-9); s.append(el_.copia().rx(90 * (i % 2) + 20).ry(-math.degrees(math.asin(np.clip(t[2], -1, 1)))).rz(math.degrees(math.atan2(t[1], t[0]))).mv(*c_))
    return soma(s)
def relogio_pe(cor='mogno', h=9, m=5):
    s = caixa(.62, .36, .5, cor, 'polido', .02) + caixa(.46, .28, 1.25, cor, 'polido', .02).mv(0, .02, .48) + caixa(.66, .36, .66, cor, 'polido', .02).mv(0, 0, 1.70) + caixa(.76, .44, .07, cor, 'polido', .02).mv(0, 0, 2.33) + chapa(curva([(-.33, 0), (-.22, .10), (-.08, .16), (0, .28), (.08, .16), (.22, .10), (.33, 0)], 3), .30, cor, 'polido', .02).rx(90).mv(0, .15, 2.39)
    return s + relogio(.25, h=h, m=m, e=.05).mv(0, -.19, 2.03) + caixa(.30, .02, .95, '#2b1a14', 'polido').mv(0, -.125, .62) + tubo([(0, -.15, 1.55), (.05, -.15, .92)], .010, 'ouro', 'metal') + cil(.085, .085, .02, 'ouro', 'metal', 28).rx(90).mv(.055, -.14, .86)
def ampulheta(h=2., areia='#e8b45a', cor='mogno', cheia=.45):
    r = h * .27; s = soma([torno([(0, z), (r * 1.25, z), (r * 1.3, z + h * .02), (r * 1.3, z + h * .05), (r * 1.2, z + h * .07), (0, z + h * .07)], cor, 'polido', 40) for z in (0, h * .93)]) + soma([torno([(.02 * h, h * .07), (.028 * h, h * .14), (.016 * h, h * .24), (.022 * h, h * .5), (.016 * h, h * .76), (.028 * h, h * .86), (.02 * h, h * .93)], cor, 'polido', 14, ang=70).mv(math.cos(a) * r * 1.08, math.sin(a) * r * 1.08, 0) for a in (.55, 2.6, 4.7)])
    f = lambda z: r * .92 * (abs(math.cos(min(max((z - .5) / .86, -.5), .5) * math.pi + math.pi / 2)) ** .55) * (1 - .0) + .03 * h * .3
    zs = np.linspace(.08, .92, 41); pf = [(f(z), z * h) for z in zs]; s = s + torno(pf, '#eaf6f6', 'vidro', 40, ang=170)
    zb = [z for z in zs if z < .08 + .84 * .5 * cheia]; s = s + torno([(0, .08 * h)] + [(f(z) * .95, z * h) for z in zb] + [(f(zb[-1]) * .5, (zb[-1] + .05) * h), (0, (zb[-1] + .10) * h)], areia, 'fosco', 36, ang=60)
    zt = [z for z in zs if .505 < z < .5 + .84 * .5 * (1 - cheia) * .9]; s = s + torno([(.0, .5 * h)] + [(f(z) * .95, z * h) for z in zt] + [(f(zt[-1]) * .5, (zt[-1] - .02) * h), (0, (zt[-1] - .05) * h)], areia, 'fosco', 36, ang=60) + tubo([(0, 0, zb[-1] * h), (0, 0, .5 * h)], .006 * h, areia, n=6)
    return s
def lanterna(h=1., acesa=True, cor='carvao'):
    r = h * .24; s = torno([(0, 0), (r * 1.25, 0), (r * 1.28, .04 * h), (r * 1.05, .08 * h), (0, .08 * h)], cor, 'metal', 6, ang=20) + torno([(r * 1.3, .70 * h), (r * 1.32, .72 * h), (r * .7, .84 * h), (r * .3, .88 * h), (r * .28, .94 * h), (0, .95 * h)], cor, 'metal', 6, ang=20) + soma([caixa(.025 * h, .025 * h, .64 * h, cor, 'metal').mv(math.cos(a) * r * 1.02, math.sin(a) * r * 1.02, .07 * h) for a in np.arange(6) * math.pi / 3]) + torno([(r * .97, .08 * h), (r * .97, .70 * h)], '#fff4d8', 'vidro', 6, ang=20)
    s = s + toro(r * .55, r * .06, cor, 'metal', 28, 6).rx(90).mv(0, 0, 1.03 * h) + cil(r * .35, r * .35, .26 * h, 'marfim', 'cera').mv(0, 0, .08 * h)
    return s + (chama_(.20 * h).mv(0, 0, .35 * h) if acesa else P())
def vela(h=.9, r=.13, castical=True, acesa=True, cor='marfim', sem=0):
    q = RS(sem); z0 = .10 if castical else 0; pt = [cp((0, 0, z0 + r * .4), (0, 0, z0 + h - r * .25), r, r * .97, cor), menos(el((0, 0, z0 + h + r * .55), (r * .8, r * .8, r * .7), cor, .02)), menos(bx((0, 0, z0 - .5), (1, 1, .5)))]
    for i in range(7): a = q.uniform(0, 6.28); L_ = q.uniform(.12, .5) * h; pt += [cp((math.cos(a) * r * .97, math.sin(a) * r * .97, z0 + h - r * .2), (math.cos(a) * r * 1.0, math.sin(a) * r * 1.0, z0 + h - L_), r * .13, r * .2, cor, r * .15)]
    s = corpo(pt, max(.008, r * .09), 'cera'); s = s + tubo([(0, 0, z0 + h - r * .3), (.01, 0, z0 + h + r * .3)], r * .05, 'preto', n=5)
    if acesa: s = s + chama_(r * 2.4).mv(0, 0, z0 + h + r * .15)
    if castical: s = s + torno([(0, 0), (r * 2.3, 0), (r * 2.5, .03), (r * 2.4, .06), (r * 1.3, .05), (r * 1.25, .16), (r * 1.4, .18), (r * 1.3, .19), (0, .12)], 'latao', 'metal', 36) + toro(r * .55, r * .12, 'latao', 'metal', 22, 8).rx(90).mv(r * 2.9, 0, r * .5)
    s.fogo = v3(0, 0, z0 + h + r * 1.0); return s
def xicara(cor='branco', c2='azul', cha='#7a3f1d', pires=True, r=.5):
    s = torno([(0, .06), (r * .5, .06), (r * .55, .0), (r * .6, .0), (r * .62, .07), (r * .85, r * .35), (r * .97, r * .8), (r * 1.02, r * 1.25), (r * 1.0, r * 1.28), (r * .96, r * 1.25), (r * .90, r * .8), (r * .75, r * .35), (0, r * .16)], cor, 'polido', 56, ang=60) + soma([torno([(r * a, r * z), (r * (a + .008), r * (z + .07))], c2, 'polido', 56) for a, z in ((1.012, 1.10),)]) + cil(r * .945, r * .955, .01, cha, 'polido', 48).mv(0, 0, r * 1.08)
    s = s + tubo([(r * .95, 0, r * 1.02), (r * 1.32, 0, r * 1.10), (r * 1.48, 0, r * .75), (r * 1.25, 0, r * .42), (r * .86, 0, r * .40)], [.05 * r * 2, .055 * r * 2, .05 * r * 2], cor, 'polido', 12, liso=6)
    if pires: s = s.mv(0, 0, .06) + torno([(0, .0), (r * .7, 0), (r * 1.25, .06), (r * 1.62, .16), (r * 1.64, .18), (r * 1.58, .18), (r * 1.2, .09), (r * .7, .045), (0, .045)], cor, 'polido', 56, ang=60) + torno([(r * 1.45, .137), (r * 1.55, .172)], c2, 'polido', 56).mv(0, 0, .004)
    s.topo = r * 1.08 + (.06 if pires else 0); return s
def bule(cor='turquesa', c2='creme', r=.6):
    s = torno([(0, 0), (r * .55, 0), (r * .58, .04), (r * .86, r * .30), (r * 1.0, r * .75), (r * .9, r * 1.15), (r * .55, r * 1.42), (r * .5, r * 1.45)], cor, 'polido', 56, ang=60) + torno([(r * .54, r * 1.44), (r * .5, r * 1.52), (r * .25, r * 1.64), (0, r * 1.67)], c2, 'polido', 40, ang=60) + esfera(r * .13, c2, 'polido', 16).mv(0, 0, r * 1.76) + torno([(r * 1.003, r * .66), (r * 1.003, r * .84)], c2, 'polido', 56)
    s = s + tubo([(-r * .85, 0, r * .55), (-r * 1.35, 0, r * .75), (-r * 1.5, 0, r * 1.25), (-r * 1.78, 0, r * 1.48)], [r * .24, r * .17, r * .11, r * .09], cor, 'polido', 16, liso=6) + tubo([(r * .82, 0, r * 1.1), (r * 1.35, 0, r * 1.25), (r * 1.55, 0, r * .8), (r * 1.3, 0, r * .4), (r * .9, 0, r * .42)], r * .085, cor, 'polido', 12, liso=6)
    s.bico = v3(-r * 1.80, 0, r * 1.5); return s
def garrafa(h=1.8, cor='#dff2ea', rolha=True, ac='vidro'):
    r = h * .19; s = torno([(0, 0), (r * .9, 0), (r, r * .12), (r, h * .55), (r * .85, h * .64), (r * .4, h * .74), (r * .36, h * .92), (r * .44, h * .925), (r * .44, h * .96), (r * .34, h * .965)], cor, ac, 48, ang=50)
    return s + (cil(r * .33, r * .37, h * .09, 'palha', 'madeira', 20, .01).mv(0, 0, h * .92) if rolha else P())
def livro_fechado(cor='carmim', w=.5, h=.7, e=.12, c2='ouro'):
    """deitado: w em x, h em y, e em z; lombada em -x"""
    s = caixa(w, h, e * .12, cor, 'cetim', .005) + caixa(w, h, e * .12, cor, 'cetim', .005).mv(0, 0, e * .88) + caixa(w * .94, h * .94, e * .8, 'marfim', 'papel', .004).mv(-w * .01, 0, e * .1) + caixa(e * .16, h, e, cor, 'cetim', .005).mv(-w / 2, 0, 0)
    return s + soma([caixa(e * .18, .02, e * 1.01, c2, 'metal', .002).mv(-w / 2 - .002, y * h, 0) for y in (-.36, -.28, .28, .36)]) + soma([caixa(w * .6, .008, .004, c2, 'metal', .001).mv(0, y * h, e) for y in (-.32, .32)]) + soma([caixa(.008, h * .64, .004, c2, 'metal', .001).mv(x * w, 0, e) for x in (-.3, .3)]) + cil(w * .12, w * .12, .004, c2, 'metal', 24).mv(0, 0, e)
CL = ['carmim', 'petroleo', 'mostarda', 'mata', 'vinho', 'cobalto', 'laranja', 'jade', 'roxo', 'nogueira', 'coral', 'marinho']
def pilha(n=6, sem=0, w=.5, h=.68, torta=1.):
    q = RS(sem); z = 0; s = P(); dx = 0
    for i in range(n): e = q.uniform(.08, .16); k = q.uniform(.8, 1.1); s = s + livro_fechado(CL[q.randint(len(CL))], w * k, h * k, e).rz(q.uniform(-22, 22) * torta + (180 if q.rand() < .5 else 0)).mv(dx + q.uniform(-.04, .04) * torta, q.uniform(-.04, .04) * torta, z); z += e
    s.topo = z; return s
def estante(w=1.6, h=2.4, n=5, sem=0, cor='nogueira'):
    q = RS(sem); s = soma([caixa(.06, .36, h, cor, 'madeira', .006).mv(x, 0, 0) for x in (-w / 2, w / 2)]) + soma([caixa(w, .36, .05, cor, 'madeira', .006).mv(0, 0, z) for z in np.linspace(0, h - .05, n + 1)]) + caixa(w, .02, h, escurecer(cor, .3), 'madeira').mv(0, .17, 0)
    for z in np.linspace(0, h - .05, n + 1)[:-1]:
        x = -w / 2 + .05
        while x < w / 2 - .12:
            e = q.uniform(.045, .10); a = q.uniform(.55, .85) * (h / n - .05)
            if q.rand() < .10: x += q.uniform(.06, .2); continue
            s = s + caixa(e * .95, .24, a, CL[q.randint(len(CL))], 'cetim', .006).ry(q.uniform(-6, 0) if q.rand() < .15 else 0).mv(x + e / 2, -.03, z + .05); x += e
    return s
def coroa(r=.6, cor='ouro', pontas=7, joias=True, forro='carmim'):
    n = 141; q = np.linspace(0, 2 * math.pi, n); z = r * (.42 + .62 * np.abs(((q / (2 * math.pi) * pontas) % 1) * 2 - 1) ** 1.25); s = P()
    for f in (1., .955): s = s + grade(np.stack([np.cos(q) * r * f, np.cos(q) * r * 1.16 * f]), np.stack([np.sin(q) * r * f, np.sin(q) * r * 1.16 * f]), np.stack([np.zeros(n), z]), cor, 'metal')
    s = s + tubo(np.stack([np.cos(q) * r * 1.0 * (1 + .155 * z / (r * 1.04)) * 1.0, np.sin(q) * r * (1 + .155 * z / (r * 1.04)), z], 1), r * .02, cor, 'metal', 6) + toro(r * 1.0, r * .06, cor, 'metal', 64, 10) + toro(r * 1.045, r * .035, cor, 'metal', 64, 8).mv(0, 0, r * .30)
    s = s + soma([esfera(r * .085, cor, 'metal', 14).mv(math.cos(a) * r * 1.17, math.sin(a) * r * 1.17, r * 1.09) for a in np.arange(pontas) / pontas * 2 * math.pi])
    if joias: s = s + soma([esfera((r * .075, r * .075, r * .095), ['carmim', 'cobalto', 'esmeralda'][i % 3], 'polido', 14).mv(math.cos(a) * r * 1.03, math.sin(a) * r * 1.03, r * .165) for i, a in enumerate(np.arange(pontas * 2) / (pontas * 2) * 2 * math.pi)])
    if forro is not None: s = s + esfera((r * .93, r * .93, r * .62), forro, 'pano', 40).mv(0, 0, r * .10)
    return s
def mascara(tipo='feliz', cor='marfim', c2='ouro', labio='carmim', r=.6, penas=None):
    s_ = 1 if tipo == 'feliz' else -1; pt = [el((0, 0, 0), (r * .80, r * .46, r * 1.05), cor), menos(el((0, r * .16, 0), (r * .74, r * .46, r * .98), cor)), menos(bx((0, r * .9, 0), (r * 2, r * .75, r * 2))), el((0, -r * .47, -r * .05), (r * .10, r * .15, r * .24), cor, r * .16)]
    for sg in (-1, 1):
        pt += [menos(el((sg * r * .32, -r * .40, r * .20), (r * .185, r * .3, r * .085), cor, .01, (0, sg * 12 * s_, 0))), tinta(el((sg * r * .32, -r * .40, r * .20), (r * .26, r * .3, r * .15), c2, .015, (0, sg * 12 * s_, 0))), tinta(el((sg * r * .46, -r * .36, -r * .20), r * .15, 'salmao', r * .16))]
    arc = [v3(x * r * .36, -r * .43 + abs(x) * r * .04, -r * .48 + s_ * (x * x) * r * .16) for x in np.linspace(-1, 1, 9)]
    pt += [tinta(corda(arc, [r * .05, r * .10, r * .05], labio)[i]) for i in range(8)] + [menos(cp(arc[i] - v3(0, r * .1, 0), arc[i + 1] - v3(0, r * .1, 0), r * .035, None)) for i in range(2, 6)] + [menos(cp(arc[i] + v3(0, r * .25, 0), arc[i + 1] + v3(0, r * .25, 0), r * .035, None)) for i in range(2, 6)]
    s = corpo(pt, r * .022, 'polido', .004)
    if penas is not None: s = s + soma([pena(k, .95 * r * 2 * f, .16).ry(g).mv(math.sin(g * R2) * r * .55, .03 + .01 * i, r * .75) for i, (g, f, k) in enumerate(((-34, .55, penas), (-18, .72, clarear(penas, .3)), (0, .8, penas), (18, .72, clarear(penas, .3)), (34, .55, penas)))])
    return s
def pena(cor='creme', h=1.4, w=.2, c2=None, curv=.18):
    """pena em pé, base em z=0"""
    n, m = 60, 9; t = np.linspace(.12, 1, n); q = RS(3); s = P(); f = np.sin(np.clip((t - .12) / .88, 0, 1) ** .62 * math.pi) ** .6; cx = lambda tt: curv * h * tt ** 2
    for sg in (-1, 1):
        u = np.linspace(0, 1, m); T_, U = np.meshgrid(t, u, indexing='ij'); fend = 1 - .35 * (np.sin(T_ * 57 + sg) > .93) * (U > .3); W_ = w * (1.0 if sg > 0 else .8) * f[:, None] * fend; X = cx(T_) + sg * U * W_; Z = T_ * h + U * W_ * .75; Y = .05 * U ** 2 * h * .25 + .006 * np.sin(T_ * 170) * U
        C = lin(cor) * (1 - .16 * (np.sin(T_ * 170) > .5))[..., None]; C = C if c2 is None else np.where((T_ > .70)[..., None], lin(c2), C); s = s + grade(X, Y, Z, C, 'papel')
    tt = np.linspace(0, .98, 30); return s + tubo(np.stack([cx(tt), 0 * tt - .004, tt * h], 1), [.016 * h, .010 * h, .003 * h], 'marfim', 'osso', 8)
def gaiola(r=.55, h=1.3, cor='latao', aberta=False, n=20):
    s = torno([(0, 0), (r * 1.08, 0), (r * 1.12, .03), (r * 1.08, .08), (0, .08)], cor, 'metal', 44)
    for i in range(n):
        a = i / n * 2 * math.pi
        if aberta and abs((a - 4.71 + math.pi) % (2 * math.pi) - math.pi) < .34: 
            z1 = h * .5; s = s + tubo([(math.cos(a) * r, math.sin(a) * r, z1), (math.cos(a) * r, math.sin(a) * r, h * .62)] + [(math.cos(a) * r * math.cos(t), math.sin(a) * r * math.cos(t), h * .62 + math.sin(t) * h * .36) for t in np.linspace(.15, 1.5, 8)], .010, cor, 'metal', 5); continue
        s = s + tubo([(math.cos(a) * r, math.sin(a) * r, .05), (math.cos(a) * r, math.sin(a) * r, h * .62)] + [(math.cos(a) * r * math.cos(t), math.sin(a) * r * math.cos(t), h * .62 + math.sin(t) * h * .36) for t in np.linspace(.15, 1.5, 8)], .010, cor, 'metal', 5)
    s = s + soma([toro(r, .013, cor, 'metal', 48, 6).mv(0, 0, z * h) for z in (.32, .62)]) + esfera(.05, cor, 'metal', 14).mv(0, 0, h) + tubo([(0, 0, h), (0, 0, h * 1.09 - .07)], .016, cor, 'metal', 8) + toro(.075, .014, cor, 'metal', 24, 8).rx(90).mv(0, 0, h * 1.09)
    if aberta: s = s + (soma([tubo([(x, 0, 0), (x, 0, h * .44)], .009, cor, 'metal', 5) for x in np.linspace(0, r * .62, 5)]) + soma([tubo([(0, 0, z), (r * .62, 0, z)], .010, cor, 'metal', 5) for z in (0, h * .44)])).rz(-125).mv(-r * .32, -r * .95, h * .06)
    return s + tubo([(-r * .5, 0, h * .34), (r * .5, 0, h * .34)], .013, 'madeira', n=6)
def espelho(h=1.9, cor='ouro', reflexo='#dfe9ee', oval=True, pe=True, ac='espelho_'):
    a, b = h * .23, h * .38; z0 = h * .56; t = np.linspace(0, 2 * math.pi, 73)[:-1]; s = chapa(np.stack([np.cos(t) * a, np.sin(t) * b], 1), .015, reflexo, ac).rx(90) + tubo(np.stack([np.cos(t) * a * 1.05, 0 * t, np.sin(t) * b * 1.03], 1), h * .026, cor, 'metal', 10, fecha=True) + tubo(np.stack([np.cos(t) * a * 1.18, 0 * t + .01, np.sin(t) * b * 1.11], 1), h * .013, cor, 'metal', 8, fecha=True)
    s = s + soma([esfera(h * .016, cor, 'metal', 10).mv(math.cos(q) * a * 1.12, -.02, math.sin(q) * b * 1.07) for q in np.arange(24) * math.pi / 12]) + (coroa(h * .06, cor, 5, False, None).mv(0, 0, b * 1.10) if oval else P()); s = s.mv(0, 0, z0)
    if pe: s = s + soma([tubo([(sg * a * 1.34, 0, z0 + .04), (sg * a * 1.36, 0, h * .14), (sg * a * 1.5, -.18, 0)], h * .014, cor, 'metal', 8, liso=5) + tubo([(sg * a * 1.36, 0, h * .14), (sg * a * 1.5, .18, 0)], h * .014, cor, 'metal', 8) + esfera(h * .024, cor, 'metal', 12).mv(sg * a * 1.34, 0, z0 + .06) for sg in (-1, 1)]) + tubo([(-a * 1.36, 0, h * .14), (a * 1.36, 0, h * .14)], h * .012, cor, 'metal', 8)
    s.centro = z0; return s
def cadeira(cor='madeira', e=1., assento=None, alta=1.):
    c2 = assento or cor; s = soma([torno([(.022, 0), (.03, .08), (.022, .2), (.028, .44)], cor, 'madeira', 10, ang=80).mv(x, y, 0) for x in (-.21, .21) for y in (-.2, .2)]) + caixa(.50, .48, .05, c2, 'madeira' if assento is None else 'pano', .02).mv(0, 0, .44) + soma([tubo([(x, .21, .44), (x, .25, .75), (x, .30, 1.05 * alta)], .024, cor, 'madeira', 8, liso=4) for x in (-.21, .21)])
    s = s + corpo([bx((0, .29, 1.02 * alta), (.24, .02, .07), cor, r=.02)], .014, 'madeira') + soma([tubo([(x, .215, .48), (x, .285, 1.0 * alta)], .012, cor, 'madeira', 6) for x in (-.12, -.04, .04, .12)]) + soma([tubo([(-.21, y, .2), (.21, y, .2)], .012, cor, 'madeira', 6) for y in (-.2, .2)]); return s
def poltrona(cor='vinho'):
    return corpo([bx((0, 0, .28), (.46, .42, .16), cor, r=.08), bx((0, -.04, .50), (.34, .38, .10), clarear(cor, .08), .0, r=.08), bx((0, .34, .78), (.44, .13, .50), cor, .04, r=.12, rot=(-8, 0, 0))] + [bx((s * .44, -.02, .48), (.11, .42, .22), cor, .03, r=.10) for s in (-1, 1)], .02, 'pano') + soma([cil(.03, .04, .13, 'nogueira', 'polido', 10).mv(x, y, 0) for x in (-.38, .38) for y in (-.34, .34)]) + soma([esfera(.016, 'ouro', 'metal', 8).mv(x, .19, z) for x in (-.2, 0, .2) for z in (.85, 1.05)])
def mesa(w=1.4, d=.9, h=.76, cor='madeira', redonda=False, toalha=None):
    if redonda: s = cil(w / 2, w / 2, .05, cor, 'madeira', 48, .012).mv(0, 0, h - .05) + torno([(.0, 0), (w * .24, 0), (w * .25, .04), (.07, .12), (.05, .3), (.08, .45), (.05, .6), (.12, h - .05)], cor, 'madeira', 24, ang=60)
    else: s = caixa(w, d, .05, cor, 'madeira', .012).mv(0, 0, h - .05) + caixa(w * .9, d * .86, .09, cor, 'madeira').mv(0, 0, h - .14) + soma([torno([(.03, 0), (.045, .08), (.03, .16), (.045, h * .6), (.045, h - .05)], cor, 'madeira', 12, ang=80).mv(x * (w / 2 - .09), y * (d / 2 - .09), 0) for x in (-1, 1) for y in (-1, 1)])
    if toalha is not None:
        n = 97; a = np.linspace(0, 2 * math.pi, n); t = np.linspace(0, 1, 8); T_, A = np.meshgrid(t, a, indexing='ij'); R_ = (w / 2 + .02) if redonda else (w / 2 + .02) / np.maximum(np.abs(np.cos(A)), np.abs(np.sin(A)) * w / d); s = s + grade(np.cos(A) * R_ * (1 + .10 * T_ * (.5 + .5 * np.sin(A * 14))), np.sin(A) * R_ * (1 + .10 * T_ * (.5 + .5 * np.sin(A * 14))), h + .012 - T_ * h * .42, toalha, 'pano') + (cil(w / 2 + .02, w / 2 + .02, .012, toalha, 'pano', 48).mv(0, 0, h) if redonda else caixa(w + .04, d + .04, .012, toalha, 'pano').mv(0, 0, h))
    s.topo = h + (.012 if toalha is not None else 0); return s
def cama(cor='mogno', colcha='cobalto', c2='creme', L_=2., w=1.1, padrao=None):
    """cabeceira em +y"""
    s = soma([torno([(.04, 0), (.05, .1), (.035, .3), (.045, a - .1), (.03, a - .03), (.06, a), (.05, a + .07), (0, a + .1)], cor, 'madeira', 14, ang=80).mv(x * w / 2, y, 0) for x in (-1, 1) for y, a in ((-L_ / 2, .7), (L_ / 2, 1.2))]) + caixa(w, .05, .75, cor, 'madeira', .02).mv(0, L_ / 2, .35) + caixa(w, .05, .30, cor, 'madeira', .02).mv(0, -L_ / 2, .28) + caixa(w * .96, L_ * .97, .12, cor, 'madeira').mv(0, 0, .25)
    s = s + corpo([bx((0, 0, .45), (w * .47, L_ * .47, .11), c2, r=.07)], .025, 'pano') + corpo([bx((0, L_ * .36, .60), (w * .32, .17, .07), 'branco', r=.07)], .02, 'pano')
    n, m = 31, 41; x = np.linspace(-1, 1, n); y = np.linspace(-L_ * .485, L_ * .20, m); X, Y = np.meshgrid(x, y, indexing='ij'); bo = np.clip((np.abs(X) - .84) / .16, 0, 1); Z = .585 + .02 * fbm(X * 3, Y * 4, 0, 3, 2) - bo ** 1.5 * .30; XX = np.sign(X) * np.minimum(np.abs(X) * w * .60, w * .515 + .012 * np.sin(Y * 22) * bo)
    if padrao is not None: P1 = ((np.floor((X + 1) * 3.0) + np.floor(Y * 3.4)) % 2 == 0)[..., None]; K = np.where(P1, lin(colcha), lin(padrao))
    else: K = lin(colcha)
    return s + grade(XX, Y, Z, K, 'pano')
def piano(cor='#1c1b22'):
    """piano de cauda; teclado para -y; pianista em y<-1"""
    ct = curva([(-.75, -.45), (-.75, .9), (-.62, 1.32), (-.25, 1.45), (.10, 1.2), (.22, .75), (.48, .45), (.75, .2), (.75, -.45)], 5); 
    s = chapa(ct, .30, cor, 'polido', .02).mv(0, 0, .62) + chapa((np.array(ct) - [0, .3]) * .97 + [0, .3], .03, cor, 'polido', .01).mv(.75, 0, 0).ry(-38).mv(-.75, 0, .94).mat(np.diag([1., 1, 1])) + caixa(1.5, .32, .12, cor, 'polido', .015).mv(0, -.60, .62) + caixa(1.32, .17, .02, 'marfim', 'polido', .004).mv(0, -.62, .74)
    s = s + soma([caixa(.018, .10, .018, 'preto', 'polido', .003).mv(-.62 + i * .0475 + .024, -.58, .758) for i in range(26) if i % 7 not in (2, 6)]) + soma([caixa(.003, .17, .001, 'cinza').mv(-.66 + i * .0475, -.62, .761) for i in range(28)]) + soma([caixa(.09, .34, .18, cor, 'polido', .02).mv(x, -.6, .62) for x in (-.72, .72)])
    s = s + soma([torno([(.03, 0), (.045, .03), (.04, .08), (.065, .45), (.075, .62)], cor, 'polido', 14, ang=80).mv(x, y, 0) for x, y in ((-.62, -.4), (.62, -.4), (-.35, 1.1))]) + chapa([(-.55, 0), (.55, 0), (.50, .28), (-.50, .28)], .02, cor, 'polido').rx(75).mv(0, -.36, .92) + tubo([(-.02, .1, .93), (.10, .1, 1.48)], .012, cor) + chapa(np.array(ct) * [.93, .93], .02, 'ouro', 'metal').mv(0, .02, .905)
    return s
def nota(tipo=1, cor='carvao', ac='cetim'):
    """nota musical, ~1 de altura; tipo 1 = colcheia, 2 = par ligado, 3 = clave de sol"""
    if tipo == 3:
        p = curva([(.02, .30), (-.10, .24), (-.13, .36), (.02, .46), (.17, .34), (.10, .16), (-.08, .12), (-.22, .28), (-.16, .50), (.04, .70), (.10, .90), (.03, 1.02), (-.05, .88), (.0, .60), (.06, .20), (.05, -.06), (-.06, -.12), (-.12, -.03)], 6); return tubo([(x, 0, z) for x, z in p], .028, cor, ac, 8) + esfera(.05, cor, ac, 12).mv(-.10, 0, -.03)
    cab = esfera((.14, .05, .10), cor, ac, 18).ry(-20)
    if tipo == 1: return cab.mv(0, 0, .1) + tubo([(.125, 0, .13), (.125, 0, .95)], .018, cor, ac, 7) + chapa([(0, 0), (.02, -.10), (.20, -.28), (.22, -.46), (.15, -.30), (0, -.20)], .03, cor, ac).rx(90).mv(.12, .015, .95)
    return cab.copia().mv(0, 0, .1) + cab.mv(.46, 0, .18) + tubo([(.125, 0, .13), (.125, 0, .90)], .018, cor, ac, 7) + tubo([(.585, 0, .21), (.585, 0, .98)], .018, cor, ac, 7) + chapa([(.108, .78), (.602, .86), (.602, 1.0), (.108, .92)], .035, cor, ac).rx(90).mv(0, .017, 0)
def mala(cor='#a5673a', w=1., h=.66, d=.34, aberta=None, adesivos=True):
    """em pé; aberta=ângulo da tampa → deitada aberta para cima"""
    if aberta is None:
        s = corpo([bx((0, 0, h / 2), (w / 2, d / 2, h / 2), cor, r=.05)], .018, 'cetim') + soma([corpo([bx((x * w * .30, 0, h / 2), (.03, d / 2 + .008, h / 2 + .008), 'nogueira', r=.02)], .014, 'cetim') for x in (-1, 1)]) + tubo([(-.13, 0, h), (-.11, 0, h + .09), (.11, 0, h + .09), (.13, 0, h)], .022, 'nogueira', 'cetim', 8, liso=4) + soma([caixa(.10, .02, .08, 'ouro', 'metal').mv(x * w * .30, -d / 2 - .015, h * .72) for x in (-1, 1)]) + soma([corpo([el((x * (w / 2 - .02), y * (d / 2 - .02), z), .06, 'nogueira')], .012, 'cetim') for x in (-1, 1) for y in (-1, 1) for z in (.02, h - .02)])
        if adesivos: s = s + cil(.10, .10, .006, 'coral', 'papel', 24).rx(90).mv(-.02, -d / 2 - .001, h * .4) + caixa(.17, .006, .11, 'ceu', 'papel').ry(12).mv(.13, -d / 2 - .003, h * .16) + chapa(estrela2d(.07, .03), .006, 'amarelo', 'papel').rx(90).mv(-.14, -d / 2 - .001, h * .7)
        return s
    def cx_(k): e = .03; return caixa(w, d * 2, e, k, 'cetim', .01) + soma([caixa(w, e, d * .8, k, 'cetim', .01).mv(0, y, 0) for y in (-d + e / 2, d - e / 2)]) + soma([caixa(e, d * 2, d * .8, k, 'cetim', .01).mv(x, 0, 0) for x in (-w / 2 + e / 2, w / 2 - e / 2)]) + caixa(w * .94, d * 1.88, .012, 'salmao', 'pano').mv(0, 0, e)
    tampa = cx_(cor).rx(180).mv(0, -d, d * .8).rx(-aberta).mv(0, d, d * .8)
    return cx_(cor) + tampa
def presente(cor='carmim', fita='creme', w=.9, h=.8, aberto=False, padrao=None):
    s = caixa(w, w, h, cor, 'cetim', .01) + caixa(w * 1.01, w * .16, h * 1.004, fita, 'cetim', .005) + caixa(w * .16, w * 1.01, h * 1.004, fita, 'cetim', .005)
    if padrao is not None: s = s + soma([cil(.05 * w, .05 * w, .01, padrao, 'cetim', 14).rx(90).mv(x * w, -w / 2, z * h) for x, z in ((-.35, .2), (-.2, .5), (-.36, .75), (.33, .25), (.2, .62), (.36, .85), (.22, .1))])
    t = caixa(w * 1.08, w * 1.08, h * .2, cor, 'cetim', .01) + caixa(w * 1.09, w * .17, h * .204, fita, 'cetim', .004) + caixa(w * .17, w * 1.09, h * .204, fita, 'cetim', .004) + laco(fita, w * .30).mv(0, 0, h * .2)
    return s + (t.mv(0, 0, h * .92) if not aberto else t.ry(-38).mv(w * .72, .1, h * .75))
def dado(r=.8, cor='marfim', pinta='carmim'):
    s = corpo([bx((0, 0, 0), (r / 2, r / 2, r / 2), cor, r=r * .13)], r * .026, 'polido'); q = r * .25; fa = {1: [(0, 0)], 2: [(-q, -q), (q, q)], 3: [(-q, -q), (0, 0), (q, q)], 4: [(-q, -q), (q, q), (-q, q), (q, -q)], 5: [(-q, -q), (q, q), (-q, q), (q, -q), (0, 0)], 6: [(-q, -q), (-q, 0), (-q, q), (q, -q), (q, 0), (q, q)]}
    def f(n): return soma([esfera((r * .085, r * .085, r * .02), pinta, 'polido', 14).mv(x, y, r / 2) for x, y in fa[n]])
    return s + f(5) + f(3).rx(90) + f(2).rx(-90) + f(1).ry(90) + f(6).ry(-90) + f(4).rx(180)
def luneta(cor='latao', ang=35, h=1.1):
    """tripé + tubo apontando para -y e para cima"""
    t = torno([(.0, -.55), (.05, -.55), (.055, -.42), (.075, -.42), (.075, .0), (.095, .0), (.095, .42), (.125, .44), (.13, .62), (.11, .62), (.10, .5)], cor, 'metal', 28) + torno([(.077, -.35), (.079, -.05)], 'mogno', 'polido', 28).esc(1.03, 1.03, 1) + cil(.105, .105, .01, '#bfe3f0', 'polido', 24).mv(0, 0, .56)
    return t.rx(90 - ang).mv(0, 0, h + .06) + soma([tubo([(0, 0, h), (math.cos(a) * .42, math.sin(a) * .42, 0)], [.022, .016], 'nogueira', 'madeira', 8) for a in (.5, 2.6, 4.71)]) + esfera(.05, cor, 'metal', 14).mv(0, 0, h)
def telefone(cor='carmim', fora=False):
    s = corpo([bx((0, .04, .16), (.30, .22, .15), cor, r=.06), bx((0, .08, .32), (.16, .12, .10), cor, .06, r=.04), menos(bx((0, -.32, .42), (.6, .30, .22), rot=(38, 0, 0)))], .013, 'polido') + (cil(.15, .15, .02, 'ouro', 'metal', 36) + cil(.055, .055, .03, 'creme', 'polido', 24) + soma([cil(.022, .022, .026, 'preto', n=12).mv(.105 * math.cos(a), .105 * math.sin(a), 0) for a in np.arange(10) * .52 + .6])).rx(52).mv(0, -.145, .235)
    f = corpo([cp((-.26, 0, 0), (.26, 0, 0), .040, None, cor), cp((-.27, 0, .0), (-.29, 0, -.08), .065, .075, cor, .03), cp((.27, 0, 0), (.29, 0, -.08), .065, .075, cor, .03)], .012, 'polido')
    s = s + soma([tubo([(x, .08, .38), (x, .08, .47), (x, -.0, .48)], .022, cor, 'polido', 8) for x in (-.12, .12)])
    if not fora: s = s + f.mv(0, .06, .51)
    s.fone = f; return s
def cabo_mola(pts, r=.03, n=30, cor='preto'):
    p = curva(pts, 40); t = np.linspace(0, n * 2 * math.pi, len(p) * 3); q = np.stack([np.interp(np.linspace(0, 1, len(t)), np.linspace(0, 1, len(p)), p[:, i]) for i in range(3)], 1); return tubo(q + np.stack([np.cos(t) * r, 0 * t, np.sin(t) * r], 1), r * .28, cor, 'polido', 5)
def cadeado(cor='latao', aberto=False, r=.6):
    s = corpo([bx((0, 0, r * .62), (r * .62, r * .24, r * .62), cor, r=r * .16)], r * .035, 'metal') + chapa(circ(r * .13, 24, 0, r * .74), .02, 'preto').rx(90).mv(0, -r * .235, 0) + chapa([(-r * .055, r * .70), (r * .055, r * .70), (r * .11, r * .36), (-r * .11, r * .36)], .02, 'preto').rx(90).mv(0, -r * .235, 0) + toro(r * .27, r * .025, 'bronze', 'metal', 30, 6).rx(90).mv(0, -r * .24, r * .6)
    a = tubo([(-r * .36, 0, r * 1.1 if not aberto else r * 1.45), (-r * .36, 0, r * 1.55), (-r * .25, 0, r * 1.88), (0, 0, r * 2.0), (r * .25, 0, r * 1.88), (r * .36, 0, r * 1.55), (r * .36, 0, r * 1.1)], r * .085, 'prata', 'metal', 12, liso=6)
    s = s + (a if not aberto else a.mv(-r * .36, 0, 0).rz(-55).mv(r * .36, 0, r * .22)); s.furo = v3(0, -r * .24, r * .7); return s
def lampada(r=.5, acesa=True, cor='#fff1c4'):
    s = torno([(r * .30, 0), (r * .34, r * .25), (r * .62, r * .75), (r * .92, r * 1.25), (r * 1.0, r * 1.7), (r * .85, r * 2.2), (r * .5, r * 2.52), (0, r * 2.62)], cor, 'vidro', 48, ang=60) + soma([toro(r * .30, r * .05, 'latao', 'metal', 28, 8).mv(0, 0, -r * .10 * i) for i in range(5)]) + torno([(0, -r * .62), (r * .12, -r * .6), (r * .28, -r * .46), (r * .29, 0), (0, 0)], 'chumbo', 'metal', 24)
    s = s + tubo([(-r * .12, 0, 0), (-r * .16, 0, r * .9), (-r * .30, 0, r * 1.45)], r * .02, 'prata', 'metal', 5, liso=4) + tubo([(r * .12, 0, 0), (r * .16, 0, r * .9), (r * .30, 0, r * 1.45)], r * .02, 'prata', 'metal', 5, liso=4)
    t = np.linspace(0, 1, 60); return s + tubo(np.stack([(t - .5) * r * .6, np.cos(t * 50) * r * .05, r * 1.45 + np.sin(t * 50) * r * .06 + np.sin(t * math.pi) * r * .18], 1), r * .022, '#ffcf70' if acesa else 'chumbo', 'luzF' if acesa else 'metal', 5)
def oculos(r=.5, cor='carvao', lente='#d9eef2'):
    s = soma([toro(r, r * .10, cor, 'polido', 48, 10).rx(90).mv(x * r * 1.28, 0, 0) + cil(r * .97, r * .97, .012, lente, 'vidro', 40).rx(90).mv(x * r * 1.28, 0, 0) for x in (-1, 1)]) + tubo([(-r * .36, 0, r * .25), (0, -r * .1, r * .45), (r * .36, 0, r * .25)], r * .07, cor, 'polido', 8, liso=5)
    return s + soma([tubo([(x * r * 2.25, 0, r * .25), (x * r * 2.42, r * .3, r * .28), (x * r * 2.4, r * 2.2, r * .25), (x * r * 2.3, r * 2.9, -r * .3)], r * .06, cor, 'polido', 8, liso=5) for x in (-1, 1)])
def globo_mesa(r=.5):
    a = np.linspace(-3.60, .25, 40); return terra_(r).ry(-22).mv(0, 0, r * 1.75) + tubo(np.stack([np.sin(a) * r * 1.16 * -1, 0 * a, np.cos(a) * r * 1.16], 1), r * .05, 'latao', 'metal', 10).ry(-22).mv(0, 0, r * 1.75) + torno([(0, 0), (r * .62, 0), (r * .64, r * .08), (r * .3, r * .16), (r * .08, r * .24), (r * .07, r * .60)], 'mogno', 'polido', 32, ang=60)
def rei_xadrez(cor='marfim', h=2., ac='polido', peca='rei'):
    k = h / 2; base = [(0, 0), (.42, 0), (.45, .08), (.42, .16), (.34, .20), (.36, .26), (.27, .36), (.19, .60)]
    if peca == 'rei': pf = base + [(.15, 1.0), (.17, 1.18), (.28, 1.24), (.28, 1.29), (.20, 1.33), (.19, 1.38), (.30, 1.66), (.29, 1.70), (.14, 1.78), (0, 1.80)]; ex = caixa(.07, .07, .30, cor, ac).mv(0, 0, 1.76) + caixa(.22, .07, .07, cor, ac).mv(0, 0, 1.90)
    elif peca == 'rainha': pf = base + [(.14, .95), (.16, 1.12), (.27, 1.18), (.27, 1.23), (.19, 1.27), (.18, 1.32), (.32, 1.62), (.24, 1.60), (0, 1.66)]; ex = esfera(.07, cor, ac, 14).mv(0, 0, 1.72) + soma([esfera(.045, cor, ac, 10).mv(math.cos(a) * .30, math.sin(a) * .30, 1.64) for a in np.arange(8) * math.pi / 4])
    elif peca == 'peao': pf = base[:6] + [(.22, .34), (.13, .58), (.14, .70), (.22, .74), (.22, .78), (.12, .80)]; ex = esfera(.22, cor, ac, 28).mv(0, 0, .96)
    elif peca == 'torre': pf = base[:6] + [(.26, .36), (.21, .70), (.22, .92), (.31, .98), (.31, 1.20), (.23, 1.20), (.23, 1.10), (0, 1.10)]; ex = P()
    elif peca == 'bispo': pf = base + [(.13, .85), (.15, 1.0), (.24, 1.05), (.24, 1.09), (.14, 1.13), (.22, 1.32), (.17, 1.52), (.05, 1.66), (0, 1.68)]; ex = esfera(.05, cor, ac, 12).mv(0, 0, 1.70)
    return (torno(pf, cor, ac, 48, ang=50) + ex).esc(k)
def sino(cor='latao', r=.6, laço=True):
    s = torno([(r * 1.0, 0), (r * 1.05, r * .04), (r * .98, r * .14), (r * .78, r * .42), (r * .66, r * .85), (r * .60, r * 1.25), (r * .42, r * 1.48), (r * .15, r * 1.56), (0, r * 1.57)], cor, 'metal', 56, ang=60) + torno([(r * .96, 0), (r * .70, r * .42), (r * .55, r * 1.2), (0, r * 1.4)], escurecer(cor, .5), 'metal', 48, ang=70) + soma([toro(a * r, r * .018, cor, 'metal', 56, 6).mv(0, 0, z * r) for a, z in ((.96, .18), (.80, .40), (.625, 1.12))]) + esfera(r * .17, 'bronze', 'metal', 18).mv(0, 0, -r * .05) + tubo([(0, 0, 0), (0, 0, r)], r * .03, 'bronze')
    return s + toro(r * .16, r * .05, cor, 'metal', 24, 8).rx(90).mv(0, 0, r * 1.70)
def cartola(r=.7, cor='#1d1b24', fita='carmim', acima=True):
    """de boca para baixo; acima=False vira de boca para cima (mágico)"""
    s = torno([(r * 1.45, .0), (r * 1.5, r * .05), (r * 1.44, r * .09), (r * .92, r * .07), (r * .86, r * .25), (r * .90, r * 1.35), (r * .94, r * 1.5), (r * .90, r * 1.55), (0, r * 1.55)], cor, 'cetim', 56, ang=60) + torno([(r * .885, r * .10), (r * .885, r * .38)], fita, 'cetim', 56).esc(1.01, 1.01, 1) + torno([(r * .84, 0.0), (r * .82, r * 1.3), (0, r * 1.3)], '#4a1a2a', 'pano', 48)
    return s if acima else s.rx(180).mv(0, 0, r * 1.55)
def maca(r=.6, cor='carmim', mordida=False, porta_=False):
    pt = [el((0, 0, r * .92), (r, r, r * .92), cor), el((0, 0, r * .55), (r * .82, r * .82, r * .55), cor, r * .1), menos(el((0, 0, r * 1.95), (r * .42, r * .42, r * .38), cor, r * .35)), menos(el((0, 0, -r * .05), (r * .3, r * .3, r * .12), cor, r * .2)), tinta(el((r * .3, -r * .4, r * 1.75), (r * .7, r * .7, r * .3), 'mostarda', r * .5))]
    if mordida: pt += [menos(el((r * 1.05, -r * .25, r * 1.05), r * .42)), menos(el((r * .95, -r * .55, r * .75), r * .30)), menos(el((r * 1.0, -r * .1, r * .65), r * .30))]
    s = corpo(pt, r * .03, 'polido', r * .01)
    if mordida: s.pinta(lambda V, C: np.where((np.linalg.norm(V - v3(r * 1.05, -r * .25, r * 1.05), axis=1) < r * .435)[:, None] | (np.linalg.norm(V - v3(r * .95, -r * .55, r * .75), axis=1) < r * .315)[:, None] | (np.linalg.norm(V - v3(r * 1.0, -r * .1, r * .65), axis=1) < r * .315)[:, None], lin('creme'), C))
    return s + tubo([(0, 0, r * 1.55), (r * .04, 0, r * 1.95), (r * .16, 0, r * 2.2)], [r * .045, r * .04, r * .06], 'nogueira', 'casca', 8, liso=5) + folha(r * .75, 'verde').rz(20).ry(-25).mv(r * .10, 0, r * 2.0)
def folha(L_=1., cor='verde', c2=None, w=.42, curv=.15, nerv=True):
    """folha deitada, haste em x=0 indo para +x"""
    n, m = 40, 15; t = np.linspace(0, 1, n); v = np.linspace(-1, 1, m); T_, V_ = np.meshgrid(t, v, indexing='ij'); W_ = w * L_ * .5 * np.sin(np.clip(T_, 0, 1) ** .75 * math.pi) ** .85 * (1 + .03 * np.sin(T_ * 60)); X = T_ * L_ + np.abs(V_) * W_ * .15; Y = V_ * W_; Z = -curv * L_ * (T_ - .4) ** 2 + np.abs(V_) ** 1.4 * W_ * .35 + .012 * L_ * np.abs(np.sin(T_ * 26 - np.abs(V_) * 4)) * np.abs(V_)
    c_ = lin(cor); C = c_ * (.86 + .28 * np.abs(np.sin(T_ * 26 - np.abs(V_) * 4)))[..., None]; C = C if c2 is None else C + (lin(c2) - C) * (np.clip(np.abs(V_) * 1.2 - .2 + .3 * fbm(T_ * 6, V_ * 3, 0, 3, 3), 0, 1))[..., None]
    s = grade(X, Y, Z, C, 'folha'); zc = -curv * L_ * (t - .4) ** 2; s = s + tubo(np.stack([t * L_, 0 * t, zc + .004], 1), [.016 * L_, .010 * L_, .003 * L_], clarear(cor, .35), 'cetim', 6) + tubo([(-.16 * L_, 0, zc[0] - .03 * L_), (0, 0, zc[0])], .016 * L_, clarear(cor, .2), n=6)
    return s
def concha(r=.6, cor='salmao', c2='creme'):
    """leque em pé, charneira embaixo"""
    g = 13; a = np.linspace(-1.18, 1.18, g * 8 + 1); t = np.linspace(0, 1, 26); T_, A = np.meshgrid(t, a, indexing='ij'); ond = np.cos((A + 1.18) / 2.36 * g * 2 * math.pi); R_ = r * 1.6 * T_ * (1 + .025 * ond * T_); bo = r * .42 * np.sin(T_ * math.pi * .62) * np.cos(A * .95) ** .5 + r * .035 * ond * T_; K = .5 + .5 * np.sin(T_ * 26); C = lin(cor)[None, None] * (1 - .55 * T_[..., None] * K[..., None] * 0) + (lin(c2) - lin(cor))[None, None] * (.30 + .5 * K * T_)[..., None]
    s = grade(R_ * np.sin(A), -bo, R_ * np.cos(A) + r * .08, C, 'polido') + grade(R_ * np.sin(A), -bo + .02 * r, R_ * np.cos(A) + r * .08, lin('rosinha'), 'polido'); return s + corpo([el((0, 0, r * .06), (r * .30, r * .10, r * .10), cor), el((r * .26, 0, r * .10), (r * .16, r * .06, r * .10), cor, .03), el((-r * .26, 0, r * .10), (r * .16, r * .06, r * .10), cor, .03)], r * .03, 'polido')
def ovo(r=.7, cor='creme', pintas=None, rachado=False, sem=1, aberto=0.):
    q = RS(sem); t = np.linspace(0, math.pi, 40 if pintas is None else 170); pf = [(r * .76 * math.sin(a) * (1 + .13 * math.cos(a) * 1), r * 1.0 * (1 - math.cos(a))) for a in t]; s = torno([(max(0, a), z) for a, z in pf], cor, 'osso', 64 if pintas is None else 260, ang=170)
    if pintas is not None: L_ = [(q.uniform(0, 6.28), q.uniform(.4, 2.8), q.uniform(.03, .11)) for _ in range(46)]; k = lin(pintas); D = np.array([[math.sin(b) * math.cos(a) * r * .76, math.sin(b) * math.sin(a) * r * .76, r * (1 - math.cos(b))] for a, b, _ in L_]); s.pinta(lambda V, C: np.where((np.min(np.linalg.norm(V[:, None] - D[None], axis=2) / (np.array([x[2] for x in L_]) * r), axis=1) < 1)[:, None], k, C))
    return s
def casca_ovo(r=.7, cor='creme', corte=.52, dentes=11, cima=False, sem=2, amp=.16):
    """meia casca com borda quebrada; cima=True é a parte de cima (apoiada no mesmo lugar)"""
    q = RS(sem); m, n = 40, 133; a = np.linspace(0, 2 * math.pi, n); on = np.interp(a / (2 * math.pi) * dentes * 2, np.arange(dentes * 2 + 1), np.append(q.uniform(-1, 1, dentes * 2) * np.tile([1, -1], dentes) * .0 + np.tile([1, -1], dentes) * q.uniform(.4, 1, dentes * 2), 0.0)); on[-1] = on[0]; b = np.arccos(np.clip(1 - 2 * (corte + amp * .5 * on), -1, 1)); u = np.linspace(0, 1, m)[:, None]
    B = (u * b[None]) if not cima else (math.pi - u * (math.pi - b[None])); R_ = r * .76 * np.sin(B) * (1 + .13 * np.cos(B)); Z = r * (1 - np.cos(B)); A = np.repeat(a[None], m, 0); return grade(R_ * np.cos(A), R_ * np.sin(A), Z, cor, 'osso') + grade(R_ * np.cos(A) * .96, R_ * np.sin(A) * .96, Z * .97 + r * .025, clarear(cor, .4), 'osso')
def olho(r=.8, iris='turquesa', palpebra=None, cilios=True, ac='polido', olhar=(0, 0)):
    """olho gigante olhando para -y"""
    s = esfera(r, '#f6efe6', ac, 56).pinta(lambda V, C: np.where(True, C * (1 - .25 * np.clip(-(-V[:, 1] / r) + .3, 0, 1))[:, None], C)); a = np.linspace(0, 2 * math.pi, 97); t = np.linspace(0, 1, 16); T_, A = np.meshgrid(t, a, indexing='ij'); R_ = r * .48 * T_; Y = -np.sqrt(r * r - R_ ** 2) - r * .012; f = .5 + .5 * np.sin(A * 24 + 3 * np.sin(A * 5)); c_ = lin(iris); C = c_ * (.45 + .75 * f * np.sin(T_ * math.pi) + .3 * (T_ < .6))[..., None]; C = np.where((T_ > .93)[..., None], c_ * .18, C); C = np.where((T_ < .42)[..., None], lin('#0a0810'), C)
    ir = grade(R_ * np.cos(A), Y, R_ * np.sin(A), C, 'polido') + esfera(r * .075, 'branco', 'luzf', 14).mv(-r * .16, -r * .985, r * .17) + esfera(r * .035, 'branco', 'luzf', 10).mv(r * .12, -r * 1.0, -r * .12); ir = ir.rx(-olhar[1]).rz(olhar[0]); s = s + ir
    if palpebra is not None:
        s = s + corpo([el((0, 0, 0), r * 1.10, palpebra), menos(el((0, 0, 0), r * 1.015)), menos(el((0, -r * 1.05, 0), (r * 1.02, r * .9, r * .56), k=r * .06))], r * .04, 'pele')
        if cilios: s = s + soma([tubo([(math.sin(g) * r * .95, -r * .62 + abs(math.sin(g)) * r * .30, r * .60 * math.cos(g) ** .8 + r * .02), (math.sin(g) * r * 1.12, -r * .95 + abs(math.sin(g)) * r * .3, r * .72 * math.cos(g) ** .8 + r * .08), (math.sin(g) * r * 1.28, -r * 1.12 + abs(math.sin(g)) * r * .3, r * .92 * math.cos(g) ** .8 + r * .22)], [r * .028, r * .02, r * .004], 'preto', 'pelo', 6, liso=4) for g in np.linspace(-1.05, 1.05, 11)])
    return s
def mao(pose='aberta', cor='pele2', manga=None, res=.022):
    """mão gigante ~2 de altura, pulso em z=0, palma para -y"""
    ds = {'aberta': [(-.36, 1.12, -.26, .0), (-.12, 1.22, -.08, 0), (.12, 1.18, .10, 0), (.33, 1.05, .28, 0)], 'relaxada': [(-.34, 1.08, -.18, .45), (-.11, 1.16, -.05, .55), (.12, 1.12, .06, .62), (.32, .98, .17, .7)], 'aponta': [(-.34, 1.16, -.05, .0), (-.11, .98, 0, 1.), (.12, .96, 0, 1.), (.32, .90, 0, 1.)], 'concha': [(-.34, 1.05, -.12, .75), (-.11, 1.12, -.03, .8), (.12, 1.08, .05, .8), (.32, .95, .12, .8)]}[pose]
    ps = lin(cor); pt = [bx((0, 0, .62), (.40, .15, .36), ps, r=.14), cp((-.02, .02, -.1), (0, .0, .35), .23, .28, ps, .12), el((-.25, -.08, .45), (.17, .13, .24), ps, .10), el((.24, -.07, .48), (.13, .11, .24), ps, .08)]
    for i, (x, L_, dx, fe) in enumerate(ds):
        l = (L_ - .55); a0 = v3(x, 0, .90 - abs(x) * .16); seg = l * .42; p = [a0]; an = 0
        for k in range(3): an += fe * (.75 if k else .35) * 1.15; L2 = seg * (1.12, .82, .62)[k]; p.append(p[-1] + v3(dx * L2 * math.cos(an), -math.sin(an) * L2, math.cos(an) * L2 * (1 if fe < 1 else 1)))
        ra = .108 if i < 3 else .092; pt += [corda(p, [ra, ra * .96, ra * .9, ra * .74], ps, .05, .02), tinta(el(p[-1] + v3(0, .10 * math.cos(an), .02), (ra * .62, ra * .5, ra * .8), 'rosinha', .012))]
    po = {'aberta': [(-.36, -.02, .42), (-.60, -.05, .66), (-.78, -.08, .92)], 'relaxada': [(-.36, -.05, .42), (-.54, -.18, .66), (-.58, -.28, .88)], 'aponta': [(-.34, -.10, .45), (-.36, -.28, .66), (-.10, -.36, .74)], 'concha': [(-.36, -.08, .42), (-.50, -.28, .62), (-.46, -.46, .80)]}[pose]
    pt += [corda(po, [.14, .118, .092], ps, .10, .02)]; s = corpo(pt, res, 'pele', .01)
    if manga is not None: s = s + torno([(.0, -.75), (.42, -.75), (.40, -.10), (.43, -.06), (.43, .06), (.36, .08), (.33, .0)], manga, 'pano', 36, ang=60).esc(1, .8, 1) + toro(.42, .05, 'creme', 'pano', 36, 8).esc(1, .8, 1).mv(0, 0, .02)
    s.palma = v3(0, -.18, .62); s.ponta = v3(ds[0][0] + ds[0][2] * (ds[0][1] - .55), 0, .9 + (ds[0][1] - .55) * 1.08); return s
def envelope(cor='marfim', selo='carmim', w=1., h=.66, aberto=False, coracao=True):
    """em pé, frente para -y (lado da aba)"""
    s = caixa(w, .035, h, cor, 'papel', .006); y = -.022
    def tri(p, dy, k): return chapa(p, .010, k, 'papel', .002).rx(90).mv(0, y - dy, 0) + tubo([(a, y - dy - .012, b) for a, b in p], w * .0035, escurecer(cor, .38), 'papel', 5, fecha=True)
    s = s + tri([(-w / 2, 0), (0, h * .52), (-w / 2, h)], .0, escurecer(cor, .12)) + tri([(w / 2, 0), (w / 2, h), (0, h * .52)], .0, escurecer(cor, .12)) + tri([(-w / 2, 0), (w / 2, 0), (0, h * .56)], .008, escurecer(cor, .04))
    if not aberto: s = s + tri([(-w / 2, h), (0, h * .40), (w / 2, h)], .016, cor) + esfera((w * .075, .02, w * .075), selo, 'cera', 24).mv(0, y - .030, h * .43)
    else: s = s + tri([(-w / 2, h), (w / 2, h), (0, h * 1.55)], -.02 - w * .13 * (selo is None), escurecer(cor, .16)) + (caixa(w * .86, .008, h * .9, 'branco', 'papel').mv(0, 0, h * .35) if selo is not None else P())
    if coracao and not aberto: s = s + coracao_(w * .035, 'rosinha', 'cera').mv(0, y - .046, h * .43)
    return s
def coracao_(r=.3, cor='carmim', ac='polido', e=.5):
    """coração gordinho, frente para -y, ponta embaixo"""
    t = np.linspace(0, 2 * math.pi, 73); x = np.sin(t) ** 3; z = (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) / 16
    u = np.linspace(0, 1, 16) ** .8; U, X = np.meshgrid(u, x, indexing='ij'); _, Z = np.meshgrid(u, z, indexing='ij'); Y = e * np.sqrt(np.clip(1 - U ** 2.6, 0, 1))
    return grade(X * U * r, -Y * r, (Z * U + .12 * (1 - U)) * r, cor, ac) + grade(X * U * r, Y * r, (Z * U + .12 * (1 - U)) * r, cor, ac)
def caixa_correio(cor='carmim'):
    """caixa de correio num poste, boca para -y; topo em z~1.5"""
    s = torno([(0, 0), (.07, 0), (.06, 1.05), (0, 1.05)], 'nogueira', 'madeira', 12); arco = [(-.24, 0), (.24, 0), (.24, .26)] + [(.24 * math.cos(a), .26 + .24 * math.sin(a)) for a in np.linspace(.1, math.pi - .1, 12)] + [(-.24, .26)]
    return s + (chapa(arco, .62, cor, 'cetim', .02).rx(90).mv(0, .31, 0) + caixa(.30, .02, .04, '#1c1420').mv(0, -.32, .30) + chapa([(0, 0), (.05, 0), (.05, .3), (.2, .3), (.2, .42), (0, .42)], .02, 'amarelo', 'cetim').rx(90).rz(90).mv(.26, .1, .22)).mv(0, 0, 1.02)
def balanco(h=3., w=.6, cor='madeira', galho=False):
    s = caixa(w, .24, .045, cor, 'madeira', .012) + soma([tubo([(x, 0, -.03), (x, 0, h)], .014, 'palha', n=6) for x in (-w * .42, w * .42)]) + soma([esfera(.03, 'palha', n=8).mv(x, 0, -.03) for x in (-w * .42, w * .42)])
    return s
def escada(h=3., w=.5, cor='madeira', passo=.3): return soma([tubo([(x, 0, 0), (x * .82, 0, h)], .032, cor, 'madeira', 8) for x in (-w / 2, w / 2)]) + soma([tubo([(-w / 2 * (1 - .18 * z / h) - .03, 0, z), (w / 2 * (1 - .18 * z / h) + .03, 0, z)], .022, cor, 'madeira', 7) for z in np.arange(passo * .8, h - .08, passo)])
def degraus(n=8, w=1.2, p=.32, h=.22, cor='pedra', ac='pedra', tapete=None, macico=True):
    """sobe para +y"""
    s = soma([caixa(w, p + .04 if macico else p * 1.06, h * (i + 1) if macico else .07, cor, ac, .012).mv(0, (i + .5) * p, 0 if macico else h * (i + 1) - .07) for i in range(n)])
    if tapete is not None: s = s + soma([caixa(w * .55, p + .02, .02, tapete, 'pano', .004).mv(0, (i + .5) * p - .01, h * (i + 1)) + caixa(w * .55, .02, h, tapete, 'pano', .004).mv(0, i * p - .012, h * i) for i in range(n)])
    s.topo = v3(0, n * p, n * h); return s
def escada_caracol(n=22, r=1., h=.2, giro=22, cor='creme', ac='cetim', corrimao='nogueira', sentido=1):
    s = tubo([(0, 0, 0), (0, 0, n * h + .8)], .07, corrimao, 'madeira', 12); pts = []
    d = chapa([(0, -.05), (r, -r * .22), (r, r * .22), (0, .05)], .05, cor, ac, .01)
    for i in range(n): a = i * giro * sentido; z = (i + 1) * h; s = s + d.copia().rz(a).mv(0, 0, z - .05); pts.append((r * .95 * math.cos(a * R2), r * .95 * math.sin(a * R2), z))
    pts = np.array(pts); s = s + tubo(pts + v3(0, 0, .62), .024, corrimao, 'madeira', 8, liso=3) + soma([tubo([p, p + v3(0, 0, .62)], .012, 'latao', 'metal', 5) for p in pts]); s.pts = pts; return s
def tenda(r=1.6, h=1.3, c1='carmim', c2='creme', topo=1.5, listras=16):
    n = listras * 6 + 1; a = np.linspace(0, 2 * math.pi, n); K = np.where((np.floor(a / (2 * math.pi) * listras + 1e-6).astype(int) % 2 == 0)[:, None], lin(c1), lin(c2)); t = np.linspace(0, 1, 14); T_, A = np.meshgrid(t, a, indexing='ij'); on = 1 + .02 * np.cos(A * listras)
    R_ = r * 1.08 * (1 - T_) ** 1.0 * (1 - .18 * np.sin(T_ * math.pi)) + .02; s = grade(R_ * on * np.cos(A), R_ * on * np.sin(A), h + topo * T_ ** 1.0, np.repeat(K[None], 14, 0), 'pano'); t2 = np.linspace(0, 1, 6); T2, A2 = np.meshgrid(t2, a, indexing='ij'); ab = np.abs((A2 - 4.712 + math.pi) % (2 * math.pi) - math.pi) < .30
    X, Y, Z = r * (1 + .02 * np.cos(A2 * listras)) * np.cos(A2), r * (1 + .02 * np.cos(A2 * listras)) * np.sin(A2), T2 * h; s = s + grade(X, Y, Z, np.where((ab & (T2 < .85))[..., None], lin('#2a1420'), np.repeat(K[None], 6, 0)), 'pano')
    s = s + soma([chapa(np.concatenate([[(-.0, 0)], [(r * 2 * math.pi / listras * .5 * (1 - math.cos(q)), -.26 * math.sin(q)) for q in np.linspace(0, math.pi, 9)]]), .015, [c2, c1][i % 2], 'pano').rx(90).mv(-r * math.pi / listras, 0, 0).rz(90).mv(r * 1.085, 0, h + .01).rz((i + .5) * 360 / listras) for i in range(listras)])
    s = s + tubo([(0, 0, h + topo), (0, 0, h + topo + .5)], .02, 'nogueira') + chapa([(0, 0), (.42, .10), (.34, .16), (.44, .24), (0, .30)], .012, c1, 'pano').rx(90).mv(0, 0, h + topo + .18) + soma([chapa([(0, 0), (.34, 0), (.10, h * .82), (0, h * .86)], .02, c1, 'pano').rx(90).mat(np.diag([sg, 1., 1])).mv(sg * -.44, -r * 1.02, 0) for sg in (-1, 1)]); return s
def moinho(cor='creme', tel='mogno', h=2.6, giro=20):
    s = torno([(.85, 0), (.80, .1), (.55, h), (.58, h + .02), (.0, h + .02)], cor, 'fosco', 10, ang=20) + torno([(.68, h), (.70, h + .05), (.50, h + .45), (.18, h + .72), (0, h + .76)], tel, 'madeira', 10, ang=50) + caixa(.42, .12, .9, 'mogno', 'madeira', .02).mv(0, -.80, 0) + soma([(janela(.24, .30, 'branco')).mv(0, -.73 + z * .10, z).rz(g) for z, g in ((1.3, 0), (1.9, 0), (1.3, 72), (1.3, -72))]) + cil(.07, .07, .4, 'nogueira').rx(90).mv(0, -.55, h + .18)
    pa = caixa(.06, .04, 1.75, 'nogueira', 'madeira') + soma([caixa(.42, .018, .022, 'nogueira', 'madeira').mv(.18, 0, z) for z in np.arange(.35, 1.75, .17)]) + soma([caixa(.018, .018, 1.4, 'nogueira', 'madeira').mv(x, 0, .35) for x in (.18, .38)]) + caixa(.36, .006, 1.36, 'creme', 'pano').mv(.19, .012, .36)
    return s + soma([pa.copia().ry(a + giro) for a in (0, 90, 180, 270)]).mv(0, -.92, h + .18) + esfera(.09, 'ouro', 'metal', 14).mv(0, -.97, h + .18)
def iglu(r=1., cor='#e9f3fb', luz='#ffcf7a'):
    """entrada para -y"""
    L_ = []; q = RS(2); n = 6
    for j in range(n):
        a0, a1 = j / n * 90 * R2, (j + 1) / n * 90 * R2; k = max(5, int(18 * math.cos(a0)))
        for i in range(k):
            b0, b1 = (i + .5 * (j % 2)) / k * 2 * math.pi, (i + 1 + .5 * (j % 2)) / k * 2 * math.pi; bm = (b0 + b1) / 2
            if j < 3 and abs((bm - 4.712 + math.pi) % (2 * math.pi) - math.pi) < .42: continue
            U, V_ = np.meshgrid(np.linspace(0, 1, 5), np.linspace(0, 1, 5), indexing='ij'); g = .035; u = g + U * (1 - 2 * g); v = g + V_ * (1 - 2 * g); bo = (16 * U * (1 - U) * V_ * (1 - V_)) ** .35; R_ = r * (.955 + .055 * bo); A = a0 + (a1 - a0) * u; B = b0 + (b1 - b0) * v
            L_.append(grade(R_ * np.cos(A) * np.cos(B), R_ * np.cos(A) * np.sin(B), R_ * np.sin(A), lin(cor) * q.uniform(.88, 1.06), 'neve'))
    for j in range(3):
        for i in range(7):  # túnel de blocos
            g = .04; U, V_ = np.meshgrid(np.linspace(0, 1, 5), np.linspace(0, 1, 5), indexing='ij'); bo = (16 * U * (1 - U) * V_ * (1 - V_)) ** .35; A = (i + g + U * (1 - 2 * g)) / 7 * math.pi; Y = -r * (.85 + (j + g + V_ * (1 - 2 * g)) * .22); R_ = r * (.45 + .03 * bo)
            L_.append(grade(R_ * np.cos(A), Y, R_ * np.sin(A), lin(cor) * q.uniform(.9, 1.05), 'neve'))
    a = np.linspace(0, math.pi, 24); y = np.linspace(-1.50, -.4, 6); A, Y = np.meshgrid(a, y, indexing='ij'); L_.append(grade(r * .43 * np.cos(A), r * Y, r * .43 * np.sin(A), '#b9cfe2', 'neve'))
    A, R_ = np.meshgrid(a, np.linspace(.36, .46, 4), indexing='ij'); L_.append(grade(r * R_ * np.cos(A), np.full(A.shape, -r * 1.51), r * R_ * np.sin(A), cor, 'neve')); A, Y = np.meshgrid(a, y, indexing='ij'); L_.append(grade(r * .36 * np.cos(A), r * Y, r * .36 * np.sin(A), '#cfe0ee', 'neve'))
    b = np.linspace(0, 2 * math.pi, 41); c_ = np.linspace(0, math.pi / 2, 14); B, C_ = np.meshgrid(b, c_, indexing='ij'); L_.append(grade(r * .945 * np.cos(C_) * np.cos(B), r * .945 * np.cos(C_) * np.sin(B), r * .945 * np.sin(C_), '#b9cfe2', 'neve'))
    return soma(L_) + cil(r * .35, r * .35, .02, luz, 'luzf', 32).rx(90).mv(0, -r * .96, 0)
def cacto(h=1.6, cor='#4f8f57', flor='rosa', bracos=2, sem=0):
    q = RS(sem); pt = [cp((0, 0, .1), (0, 0, h - .2), .22, .20, cor)]; br = [((-1, .42 * h), .30 * h), ((1, .56 * h), .26 * h), ((-1, .7 * h), .15 * h)][:bracos]
    for (sg, z), a in br: pt += [corda(curva([(sg * .1, 0, z), (sg * .40, 0, z), (sg * .50, 0, z + .14), (sg * .50, 0, z + .1 + a)], 4), [.12, .125, .12], cor, .06, .02)]
    s = corpo(pt, .02, 'cetim'); 
    def f(V): a = np.arctan2(V[:, 1], V[:, 0]); r = np.hypot(V[:, 0], V[:, 1]); k = np.where(r < .30, 1 - .055 * (np.cos(a * 11) < -.2), 1); V[:, 0] *= k; V[:, 1] *= k; return V
    s = s.deforma(f); E_ = []
    for i in range(130): a = int(q.randint(11)) / 11 * 2 * math.pi; z = q.uniform(.1, h - .1); E_.append((math.cos(a) * .215, math.sin(a) * .215, z, 1, math.degrees(a) - 90))
    s = s + replica(soma([tubo([(0, 0, 0), (d * .03, .05, abs(d) * .02)], [.003, .001], 'creme', n=4) for d in (-1, 0, 1)]), E_)
    if flor is not None: s = s + florzinha(flor, .16, 'amarelo', 9).mv(.02, 0, h - .02) + (florzinha(flor, .10, 'amarelo', 8).mv(br[0][0][0] * .50, 0, br[0][0][1] + .22 + br[0][1]) if br else P())
    return s
def broto(vaso='barro', h=.8, folhas=2, cor='#6fb457'):
    s = torno([(0, 0), (.22, 0), (.30, .42), (.35, .42), (.36, .54), (.30, .54), (.29, .46), (0, .46)], vaso, 'fosco', 36) + cil(.285, .285, .02, 'nogueira', 'terra', 28).mv(0, 0, .46) + tubo([(0, 0, .46), (.04, 0, .46 + h * .5), (-.02, 0, .46 + h)], [.028, .018], cor, 'folha', 9, liso=6)
    return s + folha(.42, cor).ry(-28).mv(.0, 0, .46 + h * .97) + folha(.36, cor).ry(-28).rz(180).mv(-.02, 0, .46 + h) + (folha(.30, cor).ry(-20).rz(30).mv(.03, 0, .46 + h * .5) if folhas > 2 else P())
def vaso(cor='azul', h=.6, c2='creme'): return torno([(0, 0), (h * .28, 0), (h * .30, h * .05), (h * .46, h * .45), (h * .36, h * .78), (h * .24, h * .9), (h * .30, h), (h * .27, h), (h * .20, h * .9), (0, h * .7)], cor, 'polido', 44, ang=60) + torno([(h * .462, h * .42), (h * .458, h * .50)], c2, 'polido', 44).esc(1.01, 1.01, 1)

# ---- flores
def flor(tipo='margarida', h=1.2, cor='branco', miolo='amarelo', caule='verde', sem=0, r=.3):
    q = RS(sem); dx = q.uniform(-.12, .12) * h; s = tubo([(0, 0, 0), (dx * .3, 0, h * .5), (dx, 0, h)], [.030 * h ** .5, .02 * h ** .5], caule, 'folha', 8, liso=6) + folha(.42 * h ** .7, caule, w=.3).ry(-38).rz(q.uniform(-40, 40)).mv(dx * .1, 0, h * .22) + folha(.36 * h ** .7, caule, w=.3).ry(-38).rz(180 + q.uniform(-40, 40)).mv(dx * .15, 0, h * .34); c_ = P()
    if tipo == 'margarida': c_ = soma([petala(r, r * .30, cor, .10).ry(-10 - 8 * (i % 2)).rz(i * 360 / 16) for i in range(16)]) + esfera((r * .30, r * .30, r * .17), miolo, 'pelo', 20)
    if tipo == 'girassol': c_ = soma([petala(r * 1.2, r * .34, cor, .10).ry(-12 - 14 * (i % 2)).rz(i * 360 / 24) for i in range(24)]) + esfera((r * .58, r * .58, r * .18), 'nogueira', 'pelo', 24) + soma([esfera(r * .035, 'mostarda', 'pelo', 6).mv(math.cos(i * 2.4) * r * .55 * math.sqrt(i / 90), math.sin(i * 2.4) * r * .55 * math.sqrt(i / 90), r * .17 * math.sqrt(max(0, 1 - i / 95))) for i in range(90)])
    if tipo == 'tulipa': c_ = soma([petala(r * 1.5, r * .95, cor, -.9).ry(-78 + 6 * (i % 2)).mv(r * .20, 0, 0).rz(i * 60 + 10) for i in range(6)])
    if tipo == 'rosa': c_ = soma([petala(r * (.55 + .5 * k / 22), r * (.55 + .7 * k / 22), escurecer(cor, .22 * (1 - k / 22)), -.8).ry(-86 + 58 * (k / 22) ** 1.6).mv(r * (.02 + .16 * k / 22), 0, 0).rz(k * 137.5) for k in range(23)])
    if tipo == 'papoula': c_ = soma([petala(r * 1.15, r * 1.25, cor, -.5).ry(-42).mv(r * .05, 0, 0).rz(i * 90 + 20) for i in range(4)]) + esfera(r * .20, 'carvao', 'pelo', 14).mv(0, 0, r * .14)
    if tipo == 'lotus': c_ = soma([petala(r * 1.25, r * .48, cor, -.45).ry(-70 + 24 * k).rz(i * 45 + k * 22) for k in range(3) for i in range(8)]) + esfera(r * .16, miolo, 'pelo', 14).mv(0, 0, r * .15)
    inc = {'margarida': 55, 'girassol': 62, 'tulipa': 6, 'rosa': 30, 'papoula': 30, 'lotus': 0}[tipo]; s = s + c_.rx(inc).mv(dx, 0, h); s.topo = v3(dx, 0, h); return s
def petala(L_, w, cor, curv=.1, ponta=.75):
    """pétala deitada indo para +x"""
    n, m = 12, 7; t = np.linspace(0, 1, n); v = np.linspace(-1, 1, m); T_, V_ = np.meshgrid(t, v, indexing='ij'); W_ = w * np.sin(np.clip(T_ * .93 + .07, 0, 1) ** ponta * math.pi) ** .7; X = T_ * L_; Y = V_ * W_ * .5; Z = -curv * L_ * T_ ** 2 * .5 + V_ ** 2 * W_ * (.18 if curv > 0 else .38); C = lin(cor) * (.80 + .24 * T_)[..., None]; return grade(X, Y, Z, C, 'folha')
def cogumelo(r=.6, h=1., cor='carmim', pintas='creme', pe='creme', sem=0, curv=.06):
    q = RS(sem); s = torno([(0, 0), (r * .30, 0), (r * .34, h * .06), (r * .22, h * .35), (r * .19, h * .72), (r * .24, h * .86)], pe, 'fosco', 28, ang=60) + torno([(r * .24, h * .62), (r * .42, h * .52), (r * .43, h * .54), (r * .22, h * .66)], pe, 'papel', 28, ang=60)
    s = s + torno([(r * .95, h * .82), (r * 1.0, h * .84), (r * .97, h * .84 + r * .20), (r * .78, h * .84 + r * .48), (r * .42, h * .84 + r * .68), (0, h * .84 + r * .74)], cor, 'polido', 56, ang=80) + torno([(r * .20, h * .80), (r * .6, h * .87), (r * .95, h * .82)], escurecer(pe, .12), 'papel', 48, ang=80) + soma([caixa(r * .72, .006, r * .05, 'bege', 'papel', .001).mv(r * .58, 0, h * .80).rz(i * 9) for i in range(40)])
    if pintas is not None:
        for i in range(17):
            a, b = i * 2.4 + q.uniform(-.2, .2), math.acos(1 - (i + .5) / 17 * .93); p = v3(math.sin(b) * math.cos(a) * r * .98, math.sin(b) * math.sin(a) * r * .98, h * .84 + math.cos(b) ** .85 * r * .73); k = q.uniform(.05, .11) * r; n = p - v3(0, 0, h * .84); n = n / v3(r * r, r * r, .55 * r * r); n /= np.linalg.norm(n); s = s + esfera((k, k, k * .35), pintas, 'fosco', 14).rx(0).ry(math.degrees(math.acos(np.clip(n[2], -1, 1)))).rz(math.degrees(math.atan2(n[1], n[0]))).mv(*p)
    return s.deforma(lambda V: V + np.stack([curv * V[:, 2] ** 2, 0 * V[:, 0], 0 * V[:, 0]], 1))

# ---- mais coisas de cenário
def poste(h=2.8, acesa=True, cor='#22252e'):
    s = torno([(.16, 0), (.17, .06), (.10, .14), (.08, .32), (.05, .40), (.04, h * .8), (.06, h * .81), (.03, h * .84)], cor, 'metal', 18, ang=60) + lanterna(.62, acesa, cor).mv(0, 0, h * .83) + tubo([(-.22, 0, h * .76), (.22, 0, h * .76)], .018, cor, 'metal'); s.luz = v3(0, 0, h * .83 + .28); return s
def cerca(L_=3., h=.6, cor='branco', passo=.22, sem=0):
    q = RS(sem); return soma([chapa([(-.06, 0), (.06, 0), (.06, h * .86), (0, h), (-.06, h * .86)], .025, cor, 'madeira').rx(90).ry(q.uniform(-3, 3)).mv(x, 0, 0) for x in np.arange(-L_ / 2 + .1, L_ / 2, passo)]) + soma([caixa(L_, .025, .05, cor, 'madeira').mv(0, .025, z * h) for z in (.28, .66)])
def banco(cor='madeira', w=1.4): return soma([caixa(w, .10, .035, cor, 'madeira', .008).mv(0, y, .42) for y in (-.16, -.04, .08)]) + soma([caixa(w, .03, .10, cor, 'madeira', .008).rx(-10).mv(0, .17 + z * .02, .55 + z) for z in (0, .14, .28)]) + soma([tubo([(x, -.18, 0), (x, -.18, .42), (x, .14, .42), (x, .24, .95)], .022, 'carvao', 'metal', 8) + tubo([(x, .16, .42), (x, .22, 0)], .022, 'carvao', 'metal', 8) for x in (-w * .42, w * .42)])
def cortina(w=1.4, h=4., cor='carmim', pregas=9, aberta=.0, lado=1):
    """pano de teatro; lado 1 = direita"""
    n, m = pregas * 8 + 1, 30; u = np.linspace(0, 1, n); z = np.linspace(0, 1, m); U, Z = np.meshgrid(u, z, indexing='ij'); pu = 1 - .62 * aberta * np.exp(-((Z - .38) / .20) ** 2) - .35 * aberta * (Z < .38) * (.38 - Z); X = (U * w * pu) * lado; Y = .10 * np.sin(U * pregas * 2 * math.pi) * (.55 + .45 * (1 - Z)); return grade(X, Y, Z * h, cor, 'pano') + (tubo([(0, -.12, h * .38), (lado * w * .22, -.18, h * .36), (lado * w * .40, -.1, h * .40)], .035, 'ouro', 'cetim', 8, liso=5) if aberta else P())
def sanefa(w=5., h=.6, cor='carmim', n=6): return soma([chapa(np.concatenate([[(-w / n / 2, 0)], [(w / n / 2 * math.cos(a), -h * math.sin(a) ** .8) for a in np.linspace(math.pi, 0, 13)], [(w / n / 2, 0)]]), .04, cor, 'pano', .01).rx(90).mv((i + .5 - n / 2) * w / n, -.02 * (i % 2), 0) + tubo([((i + .5 - n / 2) * w / n + w / n / 2 * math.cos(a), -.06, -h * math.sin(a) ** .8) for a in np.linspace(math.pi, 0, 13)], .022, 'ouro', 'cetim', 6) for i in range(n)])
def bandeirolas(A, B, n=9, flecha=.35, cores=('carmim', 'amarelo', 'turquesa', 'creme', 'laranja'), t=.22):
    A, B = np.array(A, float), np.array(B, float); u = np.linspace(0, 1, 30); p = A + (B - A) * u[:, None]; p[:, 2] -= flecha * 4 * u * (1 - u); s = tubo(p, .007, 'creme', n=4); d = B - A; rz = math.degrees(math.atan2(d[1], d[0]))
    for i in range(n): k = (i + .5) / n; c_ = [np.interp(k, u, p[:, j]) for j in range(3)]; s = s + chapa([(-t * .4, 0), (t * .4, 0), (0, -t)], .006, cores[i % len(cores)], 'papel').rx(90).rz(rz).mv(*c_)
    return s
def varal(A, B, itens, flecha=.3):
    """corda com roupas penduradas; itens = lista de (tipo, cor): camisa, calca, vestido, lencol, meia"""
    A, B = np.array(A, float), np.array(B, float); f = lambda t: A + (B - A) * t - np.array([0, 0, flecha * 4 * t * (1 - t)]); s = tubo([f(t) for t in np.linspace(0, 1, 24)], .012, 'creme', n=5); n = len(itens)
    F = dict(camisa=[(-.16, 0), (.16, 0), (.34, -.14), (.26, -.24), (.17, -.17), (.18, -.56), (-.18, -.56), (-.17, -.17), (-.26, -.24), (-.34, -.14)], calca=[(-.16, 0), (.16, 0), (.19, -.68), (.04, -.68), (0, -.24), (-.04, -.68), (-.19, -.68)],
             vestido=[(-.10, 0), (.10, 0), (.12, -.24), (.32, -.72), (-.32, -.72), (-.12, -.24)], lencol=[(-.42, 0), (.42, 0), (.42, -.82), (-.42, -.82)], meia=[(-.05, 0), (.07, 0), (.07, -.24), (.20, -.30), (.18, -.38), (-.05, -.36)])
    az = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0]))
    for i, (k, cor) in enumerate(itens):
        t = (i + .5) / n; p = f(t); c_ = np.array(F[k], float)[::-1]; m = chapa(c_, .025, cor, 'pano', seg=1).rx(90).deforma(lambda V: V + np.stack([0 * V[:, 0], .10 * np.sin(V[:, 0] * 9 + i) * np.clip(-V[:, 2], 0, 1), 0 * V[:, 0]], 1))
        s = s + m.rz(az).mv(*p) + soma([caixa(.025, .05, .07, 'madeira', 'madeira', .004).rz(az).mv(*(p + np.array([x, 0, -.03]))) for x in (-.10, .10)])
    return s
def gota(r=.5, cor='#bfe6f5', ac='vidro'):
    """gota d'água, ponta para cima, base em z=0"""
    a = np.linspace(0, math.pi, 40); return torno([(max(0., r * math.sin(x) * math.sin(x / 2) ** 1.4), r * 1.35 * (1 + math.cos(x))) for x in a][::-1], cor, ac, 48, ang=170)
def gramofone(cor='mogno', corneta='latao'):
    s = caixa(.6, .6, .28, cor, 'polido', .02) + caixa(.68, .68, .05, cor, 'polido', .015).mv(0, 0, .0) + cil(.26, .26, .03, 'preto', 'polido', 44).mv(0, 0, .29) + cil(.07, .07, .035, 'carmim', 'papel', 24).mv(0, 0, .29) + tubo([(.24, .16, .30), (.24, .14, .44), (.06, .02, .42), (.08, 0, .35)], .016, 'prata', 'metal', 8, liso=4)
    t = np.linspace(0, 1, 18); R_ = .03 + .42 * t ** 2.6; a = np.linspace(0, 2 * math.pi, 65); T_, A = np.meshgrid(t, a, indexing='ij'); c_ = curva([(.26, .22, .32), (.30, .30, .75), (.14, .10, 1.10), (-.15, -.32, 1.22)], 6); idx = np.linspace(0, len(c_) - 1, 18); C_ = np.stack([np.interp(idx, np.arange(len(c_)), c_[:, i]) for i in range(3)], 1); D = np.gradient(C_, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]; U = np.cross(D, [0, 0, 1.]); U /= np.linalg.norm(U, axis=1)[:, None]; W_ = np.cross(D, U); R2_ = (.03 + .42 * T_ ** 2.6) * (1 + .05 * np.abs(np.sin(A * 4)) * T_ ** 3); X = C_[:, None] + R2_[..., None] * (np.cos(A)[..., None] * U[:, None] + np.sin(A)[..., None] * W_[:, None]); return s + grade(X[..., 0], X[..., 1], X[..., 2], corneta, 'metal')
def novelo(r=.4, cor='carmim', sem=0):
    q = RS(sem); s = esfera(r * .93, escurecer(cor, .2), 'pano', 24)
    for i in range(12):
        n = q.randn(3); n /= np.linalg.norm(n); u = np.cross(n, [0, 0, 1.]); u /= np.linalg.norm(u) + 1e-9; w = np.cross(n, u); a = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        for k in (-.10, -.05, 0, .05, .10): h = k * r * 1.2; R_ = math.sqrt(max(r * r - h * h, 0)); s = s + tubo(n * h + R_ * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w), r * .032, varia(cor, q, .01, .1, .1), 'pano', 5, fecha=True)
    return s.mv(0, 0, r)
def engrenagem(r=.6, n=14, cor='latao', e=.12, ac='metalv', furos=5):
    a = []; 
    for i in range(n): b = i * 2 * math.pi / n; w = 2 * math.pi / n; a += [(r * .86 * math.cos(b), r * .86 * math.sin(b)), (r * .86 * math.cos(b + w * .28), r * .86 * math.sin(b + w * .28)), (r * math.cos(b + w * .38), r * math.sin(b + w * .38)), (r * math.cos(b + w * .72), r * math.sin(b + w * .72)), (r * .86 * math.cos(b + w * .82), r * .86 * math.sin(b + w * .82))]
    return chapa(a, e, cor, ac, .01, [circ(r * .10, 20)] + [circ(r * .17, 18, r * .5 * math.cos(q), r * .5 * math.sin(q)) for q in np.arange(furos) * 2 * math.pi / furos]).rx(90).mv(0, e / 2, 0)
def quadro(w=1., h=1.3, cor='ouro', tela='ceu', ac='metal', tac='fosco'):
    return caixa(w, .03, h, tela, tac, .002).mv(0, .01, 0) + soma([caixa(.10, .09, h + .2, cor, ac, .03).mv(x, 0, -.1) for x in (-w / 2 - .04, w / 2 + .04)]) + soma([caixa(w + .18, .09, .10, cor, ac, .03).mv(0, 0, z) for z in (-.1, h)])
def cavalete(h=1.7): return soma([tubo([(x * .4, 0, 0), (x * .06, .06, h)], .02, 'madeira', 'madeira', 7) for x in (-1, 1)]) + tubo([(0, .55, 0), (0, .06, h * .95)], .02, 'madeira', 'madeira', 7) + caixa(.8, .08, .035, 'madeira', 'madeira').mv(0, -.02, h * .38)
def poco(r=.6):
    q = RS(1); T = [(math.cos(a) * r, math.sin(a) * r, j * .16, 1, math.degrees(a) + 90) for j in range(4) for a in (np.arange(12) + .5 * (j % 2)) * math.pi / 6]; s = replica(caixa(.31, .18, .155, 'pedra', 'pedra', .03), T, .25, q) + cil(r * .88, r * .88, .02, '#16242e', 'polido').mv(0, 0, .35)
    return s + soma([caixa(.08, .08, 1.5, 'nogueira', 'madeira').mv(x, 0, .5) for x in (-r * .95, r * .95)]) + telhado(1.0, 1.7, .45, 'tijolo', .08).rz(90).mv(0, 0, 1.95) + tubo([(-r, 0, 1.55), (r, 0, 1.55)], .05, 'madeira', 'madeira') + tubo([(0, 0, 1.55), (0, 0, .95)], .012, 'palha') + torno([(0, .72), (.10, .72), (.14, .95), (.12, .95), (.09, .75)], 'madeira', 'madeira', 18)
def boneco_neve(cachecol='carmim', chapeu='carvao'):
    s = corpo([el((0, 0, .38), (.42, .42, .40), 'neve'), el((0, 0, .92), .30, 'neve', .03), el((0, 0, 1.34), .22, 'neve', .03), tr((0, 0, 1.15), .20, .05, cachecol, .005), cp((.12, -.18, 1.13), (.16, -.28, .82), .045, .05, cachecol, .01)], .022, 'neve') + torno([(0, 0), (.035, 0), (0, .26)], 'laranja', 'fosco', 12).rx(90).mv(0, -.20, 1.33) + soma([esfera(.026, 'preto', 'polido', 10).mv(x, -.195, 1.41) for x in (-.075, .075)]) + soma([esfera(.028, 'preto', 'polido', 10).mv(0, y, z) for y, z in ((-.285, 1.0), (-.30, .88))]) + soma([tubo([(sg * .26, 0, .98), (sg * .55, -.05, 1.2), (sg * .72, -.05, 1.38)], [.02, .012], 'nogueira', 'casca', 6) + tubo([(sg * .55, -.05, 1.2), (sg * .70, -.08, 1.18)], [.012, .006], 'nogueira', 'casca', 5) for sg in (-1, 1)])
    return s + torno([(.30, 0), (.31, .03), (.19, .04), (.18, .34), (0, .35)], chapeu, 'pano', 28).ry(8).mv(.02, 0, 1.50)
def robo(cor='#7fa3a8', c2='latao'):
    """1.4 de altura"""
    s = caixa(.56, .40, .56, cor, 'metalv', .05).mv(0, 0, .42) + caixa(.42, .36, .34, cor, 'metalv', .05).mv(0, 0, 1.06) + cil(.07, .07, .1, c2, 'metal').mv(0, 0, .97) + soma([cil(.065, .065, .04, '#ffe08a', 'luz', 18).rx(90).mv(x, -.18, 1.26) + toro(.07, .015, c2, 'metal', 20, 6).rx(90).mv(x, -.20, 1.26) for x in (-.10, .10)]) + caixa(.18, .02, .035, 'preto').mv(0, -.18, 1.12) + tubo([(0, 0, 1.4), (0, 0, 1.56)], .012, c2, 'metal') + esfera(.035, 'carmim', 'luz', 10).mv(0, 0, 1.58)
    s = s + soma([tubo([(sg * .30, 0, .86), (sg * .44, -.03, .70), (sg * .42, -.10, .50)], .045, 'chumbo', 'metalv', 10, liso=5) + corpo([el((sg * .42, -.12, .45), .075, c2), menos(cp((sg * .42, -.14, .45), (sg * .42, -.2, .30), .035))], .012, 'metal') for sg in (-1, 1)]) + soma([cil(.07, .07, .36, 'chumbo', 'metalv').mv(x, 0, .08) + corpo([bx((x, -.04, .05), (.10, .15, .05), cor, r=.03)], .015, 'metalv') for x in (-.15, .15)]) + coracao_(.075, 'coral', 'luz').mv(.12, -.21, .82) + soma([cil(.03, .03, .02, k, 'polido', 14).rx(90).mv(x, -.20, .60) for x, k in ((-.15, 'amarelo'), (-.05, 'coral'), (.05, 'turquesa'))])
    return s
def roda_gigante(r=2.4, n=12, giro=0):
    cs = ['carmim', 'amarelo', 'turquesa', 'laranja', 'violeta', 'rosa']; s = soma([toro(r * k, .035, 'creme', 'cetim', 72, 7).rx(90).mv(0, y, 0) for k in (1., .82) for y in (-.22, .22)]); z0 = r + .7
    for i in range(n):
        a = i * 2 * math.pi / n + giro; c_, z = math.cos(a), math.sin(a); s = s + soma([tubo([(0, y, 0), (r * c_, y, r * z)], .020, 'creme', 'cetim', 6) for y in (-.22, .22)]) + tubo([(r * c_, -.22, r * z), (r * c_, .22, r * z)], .02, 'latao', 'metal', 6) + (torno([(0, 0), (.20, 0), (.27, .06), (.27, .22), (.24, .22), (.22, .08), (0, .06)], cs[i % 6], 'cetim', 20) + tubo([(0, 0, .2), (0, 0, .62)], .012, 'latao', 'metal', 6) + torno([(.30, .44), (.0, .62)], cs[i % 6], 'pano', 20)).mv(r * c_, 0, r * z - .62)
        s = s + soma([esfera(.035, '#ffe08a', 'luz', 8).mv(r * math.cos(a + k), -.26, r * math.sin(a + k)) for k in (0, .17, .35)])
    s = s + cil(.16, .16, .6, 'carmim', 'cetim').rx(90).mv(0, .3, 0); s = s.mv(0, 0, z0); return s + soma([tubo([(0, y, z0), (x, y * 1.6, 0)], .055, 'petroleo', 'cetim', 8) for x in (-1.3, 1.3) for y in (-.34, .34)])
def cavalo_carrossel(cor='branco', sela='carmim', crina='ouro'):
    """cavalinho de carrossel com o mastro (o cavalo fica em z=.5)"""
    from bichos import cavalo
    c = cavalo('andando', cor=cor, crina=crina); lo, hi = c.limites(); k = 1.1 / (hi[2] - lo[2]); c = c.mv(0, -(lo[1] + hi[1]) / 2, -lo[2]).esc(k).mv(0, 0, .5)
    return c + esfera((.17, .22, .06), sela, 'cetim', 20).mv(0, .06, 1.12) + tubo([(0, .02, 0), (0, .02, 2.9)], .03, 'ouro', 'metal', 10)
def tapete(w=2., d=1.2, cor='carmim', c2='mostarda', onda=.10, sem=0):
    n, m = 41, 25; x = np.linspace(-1, 1, n); y = np.linspace(-1, 1, m); X, Y = np.meshgrid(x, y, indexing='ij'); Z = onda * np.sin(X * 4.2 + .6) * (1 - .2 * Y); B = (np.abs(X) > .86) | (np.abs(Y) > .78); D = (np.abs(X) * 1.0 + np.abs(Y) * .6 < .42) | ((np.abs(np.abs(X) - .62) + np.abs(Y) * .5) < .12); C = np.where(B[..., None], lin(c2), np.where(D[..., None], lin('petroleo'), lin(cor)))
    return grade(X * w / 2, Y * d / 2, Z, C, 'pano') + grade(X * w / 2, Y * d / 2, Z - .02, lin(cor) * .7, 'pano') + soma([tubo([(sg * w / 2, v * d / 2, float(onda * math.sin(sg * 4.2 + .6))), (sg * w * .54, v * d / 2, float(onda * math.sin(sg * 4.2 + .6)) - .04)], .010, 'creme', n=4) for sg in (-1, 1) for v in np.linspace(-.95, .95, 16)])
def castelo(cor='bege', tel='petroleo', luz=True, sem=0):
    """castelo de conto, ~4 de altura"""
    s = torre(3.2, .5, cor, tel, luz=luz, sem=1).mv(0, .4, 0) + torre(2.3, .40, cor, tel, luz=luz, sem=2).mv(-1.0, 0, 0) + torre(2.0, .42, cor, tel, luz=luz, sem=3).mv(1.05, .1, 0) + torre(2.7, .26, cor, tel, luz=luz, sem=4).mv(.55, .9, 0) + torre(1.5, .30, cor, tel, luz=luz, sem=5).mv(-.55, -.55, 0) + torre(1.5, .30, cor, tel, luz=luz, sem=6).mv(.6, -.55, 0)
    s = s + caixa(1.2, .4, 1.0, cor, 'pedra').mv(0, -.5, 0) + soma([caixa(.12, .42, .12, cor, 'pedra').mv(x, -.5, 1.0) for x in np.arange(-.3, .4, .2)]) + chapa([(-.22, 0), (.22, 0), (.22, .42)] + [(.22 * math.cos(t), .42 + .24 * math.sin(t)) for t in np.linspace(.3, 2.84, 7)] + [(-.22, .42)], .1, 'nogueira', 'madeira').rx(90).mv(0, -.66, 0) + caixa(2.2, .5, .8, cor, 'pedra').mv(0, .1, 0); return s
