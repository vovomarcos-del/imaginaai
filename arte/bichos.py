# -*- coding: utf-8 -*-
"""Bichos das cartas. Todos olham para -y; rz=90 vira para a direita, rz=-90 para a esquerda."""
from nucleo import *
from gente import v3, florzinha

def _olho(x, y, z, r, cor='preto', brilho=True):
    s = esfera(r, cor, 'polido', 12).mv(x, y, z)
    return s + (esfera(r * .3, 'branco', 'luzf', 8).mv(x - r * .25, y - r * .82, z + r * .42) if brilho else None)

def quadrupede(cor='#c8622a', cb='creme', cp_=None, L=.30, rb=.13, h=.42, pesc=.16, cab=.115, foc=.12, orelha='ponta', cauda='raposa', perna=.036, pose='parado', olho=.018, cauda_cor=None, pata=None, foc_cor=None, cabd=(0, 0, 0), res=.013, extra=None, ac='pelo', nariz='preto', orc=1., ccau=1., fr=1.):
    """corpo genérico de quatro patas"""
    cp_ = ou(cp_, cor); pata = ou(pata, cp_); pt = []; X = []
    if pose == 'sentado':
        qd = v3(0, L * .55, rb * 1.15); pe = v3(0, -L * .32, h * 1.02)
        pt += [cp(qd, pe, rb * 1.12, rb * .92, cor, .02), el(qd + v3(-rb * .55, -.02, -.03), (rb * .75, rb * 1.1, rb * .95), cor, .04), el(qd + v3(rb * .55, -.02, -.03), (rb * .75, rb * 1.1, rb * .95), cor, .04)]
        for s in (-1, 1):
            pt += [cp(pe + v3(s * rb * .55, -.01, -.05), v3(s * rb * .5, -L * .52, perna * .9), perna * 1.35, perna, cp_, .03), cp(v3(s * rb * .5, -L * .52, perna * .8), v3(s * rb * .5, -L * .66, perna * .7), perna * 1.05, perna * .95, pata, .012)]
            pt += [cp(v3(s * rb * 1.0, L * .3, perna), v3(s * rb * 1.0, -L * .12, perna * .8), perna * 1.1, perna, pata, .02)]
        pt += [tinta(el(pe + v3(0, -rb * .95, -.05), (rb * .62, rb * .6, rb * 1.35), cb, .05))]
        B = pe + v3(0, -.05, pesc + cab * .75) + v3(*cabd); base = pe; rabo = v3(0, L * .95, rb * .7)
    elif pose == 'deitado':
        z = rb * .95; pt += [cp((0, L * .7, z), (0, -L * .6, z), rb * 1.05, rb * .95, cor, .02)]
        for s in (-1, 1):
            pt += [cp(v3(s * rb * .6, -L * .6, perna), v3(s * rb * .55, -L * 1.35, perna), perna * 1.2, perna, pata, .02), el((s * rb * .75, L * .55, z * .8), (rb * .6, rb * 1.1, rb * .8), cor, .03), cp(v3(s * rb * 1.0, L * .5, perna), v3(s * rb * 1.05, L * .05, perna), perna * 1.1, perna, pata, .02)]
        base = v3(0, -L * .75, z * 1.2); B = base + v3(0, -pesc * .6, pesc * .8 + cab * .5) + v3(*cabd); rabo = v3(0, L * 1.05, z * .8)
    else:
        pt += [cp((0, L * .78, h), (0, -L * .72, h * 1.02), rb, rb * 1.05, cor, .02), tinta(el((0, 0, h - rb * .95), (rb * .75, L * 1.1, rb * .55), cb, .05))]
        pas = {'parado': [(0, 0), (0, 0), (0, 0), (0, 0)], 'andando': [(-.10, .01), (.08, .02), (.10, .02), (-.08, .0)], 'correndo': [(-.24, .10), (-.18, .14), (.24, .12), (.18, .10)]}[pose]
        for (s, y), (dy, dz) in zip(((-1, -L * .7), (1, -L * .62), (-1, L * .74), (1, L * .68)), pas):
            tr_ = y > 0; q = v3(s * rb * .55, y, h - rb * .25); p = v3(s * rb * .58, y + dy, perna * .9 + dz); j = (q + p) / 2 + v3(0, (.045 if tr_ else -.012) * (h / .42), .0)
            pt += [cp(q, j, perna * (1.75 if tr_ else 1.5), perna * 1.02, cor, .03), cp(j, p, perna * 1.0, perna * .82, cp_, .01), cp(p, p + v3(0, -perna * .7, -perna * .1), perna * .95, perna * .85, pata, .008)]
        base = v3(0, -L * .82, h + rb * .35); B = base + v3(0, -pesc * .55, pesc + cab * .35) + v3(*cabd); rabo = v3(0, L * .98, h + rb * .3)
    pt += [cp(base, B - v3(0, -cab * .25, cab * .3), rb * .82, cab * .78, cor, .04)]
    pt += [el(B, (cab, cab * 1.02, cab * .95), cor, .02), cp(B + v3(0, -cab * .6, -cab * .22), B + v3(0, -cab * .85 - foc, -cab * .34), cab * .52 * fr, cab * .28 * fr ** 1.6, ou(foc_cor, cor), .03)]
    pt += [tinta(el(B + v3(0, -cab * 1.0 - foc * .35, -cab * .62), (cab * .8, cab * .7 + foc * .7, cab * .42), cb, .03))]
    pt += [el(B + v3(0, -cab * .85 - foc - cab * .22, -cab * .26), (cab * .17, cab * .14, cab * .13), nariz, .003)]
    for s in (-1, 1):
        if orelha == 'ponta': pt += [cp(B + v3(s * cab * .55, .01, cab * .55), B + v3(s * cab * .78, .02, cab * (1.0 + .75 * orc)), cab * .34, cab * .06, cor, .02), tinta(el(B + v3(s * cab * .64, -cab * .28, cab * 1.0), (cab * .16, cab * .2, cab * .4), cb, .01))]
        if orelha == 'redonda': pt += [el(B + v3(s * cab * .72, .01, cab * .75), (cab * .34 * orc, cab * .16, cab * .34 * orc), cor, .01)]
        if orelha == 'caida': pt += [cp(B + v3(s * cab * .72, .0, cab * .5), B + v3(s * cab * 1.12, -.0, -cab * .45), cab * .2, cab * .3, ou(foc_cor, cp_), .01)]
        if orelha == 'longa': pt += [cp(B + v3(s * cab * .35, .02, cab * .7), B + v3(s * cab * .55, .08, cab * 2.5 * orc), cab * .22, cab * .16, cor, .02), tinta(el(B + v3(s * cab * .46, -.01, cab * 1.7 * orc), (cab * .11, cab * .22, cab * .8), 'rosinha', .01))]
        if orelha == 'folha': pt += [cp(B + v3(s * cab * .5, .03, cab * .45), B + v3(s * cab * 1.55, .07, cab * .75), cab * .2, cab * .12, cor, .015)]
    if cauda == 'raposa': pt += [corda([rabo, rabo + v3(.06, .12, .02), rabo + v3(.13, .28, .10), rabo + v3(.10, .42, .22)] if pose != 'sentado' else [rabo, rabo + v3(.16, .02, -.03), rabo + v3(.27, -.14, -.02), rabo + v3(.24, -.32, .03)], [.05 * ccau, .085 * ccau, .10 * ccau, .055 * ccau], cor, .03), tinta(el(rabo + (v3(.10, .42, .22) if pose != 'sentado' else v3(.24, -.34, .03)), .11 * ccau, ou(cauda_cor, cb), .04))]
    if cauda == 'gato': pt += [corda(curva([rabo, rabo + v3(.02, .14, .04), rabo + v3(.04, .22, .22), rabo + v3(-.03, .26, .38), rabo + v3(-.08, .20, .44)], 4) if pose != 'sentado' else curva([rabo, rabo + v3(.15, .0, -.05), rabo + v3(.22, -.18, -.05), rabo + v3(.10, -.36, -.05)], 4), [.034 * ccau, .03 * ccau, .024 * ccau], ou(cauda_cor, cor), .02)]
    if cauda == 'curta': pt += [cp(rabo, rabo + v3(0, .05, .03), rb * .3, rb * .2, ou(cauda_cor, cb), .02)]
    if cauda == 'cavalo': pt += [corda([rabo, rabo + v3(0, .09, .02), rabo + v3(0, .14, -.14), rabo + v3(0, .12, -.34)], [.03, .055, .06, .015], cauda_cor or 'preto', .02)]
    if cauda == 'cao': pt += [corda([rabo, rabo + v3(.0, .08, .08), rabo + v3(.02, .10, .19)], [.034 * ccau, .028 * ccau, .015 * ccau], ou(cauda_cor, cor), .02)]
    if extra: pt += extra(B, base, rabo, cab)
    g = corpo(pt, res, ac, .006)
    g = g + _olho(-cab * .46, *(B + v3(0, -cab * .82, cab * .12))[1:], olho).mv(B[0], 0, 0) + _olho(cab * .46, *(B + v3(0, -cab * .82, cab * .12))[1:], olho).mv(B[0], 0, 0)
    g.cabeca, g.base, g.rabo = B, base, rabo; g.dorso = v3(0, 0, h + rb)
    return g

def raposa(pose='sentado', cor='#cf6426', cb='creme', **k): return quadrupede(cor, cb, None, .27, .105, .36, .10, .105, .115, 'ponta', 'raposa', .03, pose, .016, pata='nogueira', **k)
def gato(pose='sentado', cor='carvao', cb=None, olho_cor='ambar', **k):
    g = quadrupede(cor, ou(cb, cor), None, .24, .095, .32, .07, .108, .02, 'ponta', 'gato', .027, pose, .001, **{**dict(orc=.75), **k}); B = g.cabeca
    for s in (-1, 1): g = g + esfera((.026, .012, .028), olho_cor, 'luzf', 12).mv(B[0] + s * .046, B[1] - .089, B[2] + .018) + esfera((.007, .008, .024), 'preto', 'polido', 8).mv(B[0] + s * .046, B[1] - .099, B[2] + .018)
    g = g + soma([tubo([(B[0] + s * .03, B[1] - .118, B[2] - .03), (B[0] + s * .16, B[1] - .10, B[2] - .03 + d)], .0022, 'cinza', n=4) for s in (-1, 1) for d in (-.02, .0, .02)])
    g.cabeca = B; return g
def cachorro(pose='parado', cor='#a8723f', cb='creme', **k): return quadrupede(cor, cb, None, .23, .10, .30, .08, .10, .085, 'caida', 'cao', .03, pose, .016, foc_cor=escurecer(cor, .1), **k)
def lobo(pose='sentado', cor='#6c7486', cb='#d8d9dc', **k): return quadrupede(cor, cb, None, .33, .13, .46, .13, .125, .14, 'ponta', 'raposa', .036, pose, .017, cauda_cor='chumbo', **k)
def urso(pose='sentado', cor='#6a4630', cb='#a87e55', **k): return quadrupede(cor, cb, None, .40, .25, .46, .10, .19, .10, 'redonda', 'curta', .085, pose, .022, cauda_cor=cor, res=.018, **k)
def rato(pose='sentado', cor='#8d8790', cb='rosinha', **k): return quadrupede(cor, cb, 'rosinha', .14, .085, .14, .02, .075, .05, 'redonda', 'gato', .016, pose, .013, cauda_cor='rosa', orc=1.7, ccau=.42, nariz='rosa', res=.009, **k)
def coelho(pose='sentado', cor='#efe9df', cb='branco', **k): return quadrupede(cor, cb, None, .18, .105, .20, .04, .095, .03, 'longa', 'curta', .03, pose, .017, nariz='rosa', **k)
def cavalo(pose='parado', cor='#7a4a2c', cb=None, crina='preto', **k):
    def ex(B, base, rabo, cab): return [corda([B + v3(0, .04, cab * .9), B + v3(0, .14, .02), base + v3(0, .12, .12)], [.04, .055, .05], crina, .02), el(B + v3(0, -cab * .3, cab * .95), (.03, .05, .05), crina, .02)]
    return quadrupede(cor, ou(cb, cor), None, .42, .165, .74, .36, .115, .20, 'ponta', 'cavalo', .042, pose, .02, pata='carvao', foc_cor=escurecer(cor, .2), extra=ex, orc=.6, cauda_cor=crina, res=.017, fr=1.35, **k)
def cervo(pose='parado', cor='#a8693a', cb='creme', galhada=True, luzes=False, **k):
    g = quadrupede(cor, cb, None, .34, .125, .66, .28, .095, .13, 'folha', 'curta', .028, pose, .018, pata='nogueira', res=.014, **k); B = g.cabeca; r = np.random.RandomState(2)
    p = [esfera(.016, 'creme', 'pelo', 8).esc(1, 1, .5).mv(s * .118 * math.cos(a), y, .66 + .125 * math.sin(a)) for s in (-1, 1) for y, a in [(-.05, .5), (.05, .2), (.14, .55), (.22, .25), (.0, .9), (.17, .95)]] if pose in ('parado', 'andando') else []
    if galhada:
        for s in (-1, 1):
            H_ = [B + v3(s * .035, .02, .08), B + v3(s * .10, .06, .20), B + v3(s * .22, .08, .32), B + v3(s * .26, .02, .50), B + v3(s * .22, -.05, .60)]
            p += [tubo(H_, [.020, .018, .015, .011, .004], 'bege', 'osso', 8, liso=5)] + [tubo([a, a + v3(s * dx, dy, dz)], [.012, .003], 'bege', 'osso', 6) for a, dx, dy, dz in [(H_[1], -.0, -.10, .12), (H_[2], -.05, -.04, .15), (H_[2], .12, .0, .09), (H_[3], .10, .02, .10), (H_[3], -.07, -.02, .11)]]
            if luzes: p += [esfera(.018, 'chama', 'luz', 10).mv(*(a + v3(s * dx, dy, dz))) for a, dx, dy, dz in [(H_[1], -.0, -.10, .12), (H_[2], -.05, -.04, .15), (H_[2], .12, .0, .09), (H_[3], .10, .02, .10), (H_[4], 0, 0, 0)]]
    q = g + soma(p); q.cabeca, q.dorso = B, g.dorso; return q
def ovelha(pose='parado', cor='#f1ece0', cara='carvao', **k):
    r = np.random.RandomState(5); pt = [cp((0, .20, .36), (0, -.18, .38), .19, .19, cor, .02)]
    for i in range(120):
        a, b = r.uniform(0, 6.28), math.acos(r.uniform(-1, 1)); n = v3(math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b)); pt += [el(v3(0, .20 * np.sign(n[1]) * min(1, abs(n[1]) * 1.6), .37) + n * v3(.20, .20, .19), .058, cor, .012)]
    for s in (-1, 1):
        for y in (-.17, .19): pt += [cp((s * .09, y, .22), (s * .09, y, .03), .032, .027, cara, .005)]
    B = v3(0, -.44, .46); pt += [el(B, (.085, .12, .10), cara, .005, (25, 0, 0)), cp(B + v3(0, -.04, -.02), B + v3(0, -.10, -.06), .065, .045, cara, .02)]
    for s in (-1, 1): pt += [cp(B + v3(s * .07, .03, .05), B + v3(s * .17, .05, .02), .026, .02, cara, .01)]
    for i in range(9): a = i * .7; pt += [el(B + v3(math.cos(a) * .05, .05 + math.sin(a) * .04, .095), .045, cor, .01)]
    g = corpo(pt, .013, 'pelo', .005); g = g + _olho(-.045, B[1] - .088, B[2] + .02, .017, 'branco', False) + _olho(.045, B[1] - .088, B[2] + .02, .017, 'branco', False) + _olho(-.045, B[1] - .103, B[2] + .02, .008, 'preto', False) + _olho(.045, B[1] - .103, B[2] + .02, .008, 'preto', False)
    g.cabeca = B; g.dorso = v3(0, 0, .58); return g
def elefante(cor='#8b8f9c', pose='parado', tromba='baixo', res=.026):
    pt = [el((0, .15, .95), (.46, .62, .48), cor), el((0, -.25, 1.0), (.42, .4, .45), cor, .15)]
    for s in (-1, 1):
        for y in (-.30, .42): pt += [cp((s * .24, y, .75), (s * .25, y + (.08 * s if pose == 'andando' else 0), .13), .16, .145, cor, .06), el((s * .25, y - .02 + (.08 * s if pose == 'andando' else 0), .07), (.16, .17, .08), escurecer(cor, .12), .03)]
    B = v3(0, -.72, 1.28); pt += [el(B, (.29, .31, .33), cor, .10)]
    tb = {'baixo': [(0, -.95, 1.22), (0, -1.12, .98), (0, -1.16, .66), (0, -1.10, .36), (0, -1.2, .22)], 'alto': [(0, -.95, 1.2), (0, -1.22, 1.14), (0, -1.42, 1.36), (0, -1.42, 1.72), (0, -1.30, 1.95)]}[tromba]
    pt += [corda(curva(tb, 5), [.15, .115, .09, .07, .055], cor, .06, .03)]
    for s in (-1, 1): pt += [el((s * .43, -.56, 1.26), (.30, .05, .38), escurecer(cor, .06), .04, (0, s * -14, s * 28)), tinta(el((s * .46, -.62, 1.22), (.2, .06, .26), mistura(cor, 'rosinha', .45), .06)), cp((s * .13, -.98, 1.05), (s * .17, -1.24, 1.0), .042, .018, 'marfim', .008)]
    pt += [corda([(0, .74, 1.05), (0, .86, .85), (0, .84, .6)], [.04, .025, .03], cor, .03)]
    g = corpo(pt, res, 'pedra', .01) + _olho(-.17, -.965, 1.35, .03) + _olho(.17, -.965, 1.35, .03); g.cabeca = B; g.dorso = v3(0, .12, 1.42); g.tromba = v3(*tb[-1]); return g

def coruja(cor='#7b5a3c', cb='#dcc49a', olho='ambar', asas=0., res=.012):
    pt = [el((0, .0, .30), (.205, .18, .29), cor), el((0, -.02, .60), (.20, .175, .17), cor, .06), tinta(el((0, -.16, .28), (.15, .10, .24), cb, .03))]
    for s in (-1, 1):
        pt += [cp((s * .11, -.02, .72), (s * .17, -.05, .86), .05, .012, cor, .03), tinta(el((s * .085, -.17, .62), (.092, .06, .092), cb, .012))]
        if not asas: pt += [el((s * .20, .02, .30), (.05, .13, .24), escurecer(cor, .25), .012, (12, 0, 0))]
        else: pt += [el((s * (.2 + .30 * asas), .04, .42 + .16 * asas), (.34, .045, .16), escurecer(cor, .2), .03, (0, s * -28 * asas, 0)), el((s * (.2 + .55 * asas), .05, .36 + .28 * asas), (.24, .03, .12), escurecer(cor, .35), .03, (0, s * -10 * asas, 0))]
        pt += [cp((s * .07, -.10, .03), (s * .07, -.16, .02), .028, .02, 'ambar', .008)]
    pt += [cp((0, .12, .14), (0, .22, -.02), .10, .06, escurecer(cor, .2), .03)]
    g = corpo(pt, res, 'pelo', .005)
    for s in (-1, 1): g = g + esfera((.066, .03, .066), olho, 'polido', 18).mv(s * .085, -.182, .625) + esfera((.036, .02, .036), 'preto', 'polido', 14).mv(s * .083, -.202, .625) + esfera(.010, 'branco', 'luzf', 8).mv(s * .083 - .014, -.222, .642)
    g = g + torno([(0, -.085), (.012, -.06), (.03, 0), (0, .02)], 'ambar', 'polido', 12, ang=80).rx(-25).mv(0, -.20, .585)
    r = np.random.RandomState(1)
    g = g + soma([esfera((.020, .008, .014), escurecer(cor, .1), 'pelo', 8).mv(x + (.02 if j % 2 else 0), -.17 - .02 * (1 - (x / .15) ** 2) + (z - .3) ** 2 * .25, z) for j, z in enumerate((.16, .22, .28, .34, .40)) for x in (-.09, -.05, -.01, .03, .07)])
    g.cabeca = v3(0, 0, .62); return g

def passaro(cor='azul', cb='creme', pose='pousado', asa=None, bico='ambar', cauda=1., res=.012, crista=False):
    """pousado (pés em z=0) ou voando (centro em 0)"""
    asa = ou(asa, escurecer(cor, .22)); pt = []
    if pose == 'pousado':
        pt += [cp((0, .06, .17), (0, -.05, .24), .115, .10, cor, .02), el((0, -.09, .37), (.085, .088, .085), cor, .04), tinta(el((0, -.14, .20), (.09, .08, .13), cb, .03)), cp((0, .15, .14), (0, .36 * cauda, .05), .055, .032, asa, .03)]
        for s in (-1, 1): pt += [el((s * .10, .05, .19), (.032, .15, .085), asa, .012, (-22, 0, 0)), cp((s * .04, 0, .08), (s * .04, -.01, .012), .011, .010, bico, .004), cp((s * .04, .0, .010), (s * .045, -.06, .010), .010, .008, bico, .004)]
        H = v3(0, -.09, .37)
    else:
        pt += [cp((0, .10, 0), (0, -.10, .02), .075, .085, cor, .02), el((0, -.21, .06), (.075, .08, .075), cor, .04), tinta(el((0, -.05, -.07), (.07, .2, .05), cb, .03))]
        up = {'voando': .55, 'planando': .12, 'abaixo': -.45}[pose]
        for s in (-1, 1):
            a = v3(s * .06, -.03, .04); b = a + v3(s * .24, -.03, up * .30); c_ = b + v3(s * .26, .10, up * .22 + .0)
            pt += [el((a + b) / 2, (.16, .095, .022), asa, .02, (0, -s * math.degrees(math.atan2(up * .30, .24)), s * 6)), el((b + c_) / 2 + v3(0, .02, 0), (.20, .058, .014), asa, .03, (0, -s * math.degrees(math.atan2(up * .22, .26)), s * 26)), el((b + c_) / 2 + v3(-s * .05, .07, -.01), (.15, .05, .012), asa, .03, (0, -s * math.degrees(math.atan2(up * .22, .26)), s * 38))]
        for k in (-1, 0, 1): pt += [cp((0, .16, .0), (k * .07, .36 * cauda, .0), .035, .022, asa, .02)]
        H = v3(0, -.21, .06)
    if crista: pt += [cp(H + v3(0, .0, .06), H + v3(0, .05, .16), .02, .006, cor, .02), cp(H + v3(0, .03, .06), H + v3(0, .09, .13), .02, .006, cor, .02)]
    pt += [cp(H + v3(0, -.07, -.01), H + v3(0, -.145, -.022), .026, .006, bico, .004)]
    g = corpo(pt, res, 'pelo', .005) + _olho(-.052, H[1] - .052, H[2] + .02, .013) + _olho(.052, H[1] - .052, H[2] + .02, .013); g.cabeca = H; return g

def bando(n, rnd, caixa_, e=(.5, 1.), cor='carvao', rz=(60, 120), poses=('voando', 'planando', 'abaixo')):
    """pássaros simples ao longe; caixa_=((x0,x1),(y0,y1),(z0,z1))"""
    f = [passaro(cor, cor, p, res=.022) for p in poses]
    return soma([replica(f[k], [[rnd.uniform(*caixa_[0]), rnd.uniform(*caixa_[1]), rnd.uniform(*caixa_[2]), rnd.uniform(*e), rnd.uniform(*rz)] for i in range(n) if i % len(f) == k], 0, rnd) for k in range(len(f))])

def cisne(cor='branco'):
    pt = [el((0, .05, .10), (.17, .30, .14), cor), cp((0, .28, .14), (0, .42, .24), .08, .03, cor, .05), corda(curva([(0, -.18, .14), (0, -.30, .24), (0, -.24, .42), (0, -.20, .56), (0, -.28, .63)], 5), [.075, .05, .04, .038, .045], cor, .05, .01), el((0, -.31, .63), (.048, .065, .045), cor, .02), cp((0, -.36, .62), (0, -.45, .59), .024, .012, 'laranja', .004), tinta(el((0, -.35, .64), (.03, .025, .02), 'preto', .006))]
    for s in (-1, 1): pt += [el((s * .13, .10, .19), (.05, .25, .12), cor, .02, (12, s * 12, 0))]
    return corpo(pt, .013, 'pelo') + _olho(-.036, -.325, .648, .008) + _olho(.036, -.325, .648, .008)

def pinguim(cor='#23283a', cb='branco', cachecol=None):
    pt = [el((0, 0, .32), (.19, .17, .32), cor), el((0, -.01, .66), (.135, .13, .14), cor, .08), tinta(el((0, -.15, .30), (.145, .10, .27), cb, .02)), tinta(el((-.06, -.12, .665), (.055, .05, .07), cb, .012)), tinta(el((.06, -.12, .665), (.055, .05, .07), cb, .012)), tinta(el((0, -.14, .53), (.08, .05, .035), 'ambar', .03))]
    for s in (-1, 1): pt += [el((s * .20, .0, .34), (.03, .075, .20), cor, .015, (0, s * 14, 0)), el((s * .08, -.10, .02), (.065, .10, .025), 'laranja', .01)]
    if cachecol: pt += [tr((0, 0, .53), .135, .045, cachecol, .004), cp((.09, -.12, .52), (.12, -.17, .30), .04, .04, cachecol, .01)]
    pt += [cp((0, -.12, .65), (0, -.21, .63), .032, .012, 'laranja', .004)]
    g = corpo(pt, .012, 'pano', .005) + _olho(-.055, -.137, .685, .014) + _olho(.055, -.137, .685, .014); g.cabeca = v3(0, 0, .66); return g

def tartaruga(cor='#6f8a4a', casco='#7a5630', res=.017):
    pt = [el((0, .0, .16), (.40, .46, .12), cor), el((0, .02, .20), (.44, .50, .31), casco, .0), menos(bx((0, 0, -.32), (1, 1, .42), casco)), el((0, .02, .17), (.38, .44, .07), 'bege', .01)]
    for s in (-1, 1): pt += [cp((s * .27, -.32, .12), (s * .40, -.44, .04), .085, .07, cor, .02), cp((s * .27, .34, .12), (s * .36, .46, .04), .08, .065, cor, .02)]
    pt += [cp((0, -.42, .17), (0, -.60, .30), .085, .08, cor, .03), el((0, -.67, .34), (.10, .125, .09), cor, .03), cp((0, .46, .10), (0, .60, .05), .04, .012, cor, .02), tinta(el((0, -.78, .30), (.08, .03, .012), 'nogueira', .008))]
    g = corpo(pt, res, 'polido', .006)
    # placas do casco
    pl = [(0, 0)] + [(1, a) for a in range(0, 360, 60)] + [(2, a) for a in range(0, 360, 30)]; q = []
    for an, a in pl:
        t = [0, .62, 1.12][an]; R_ = [.20, .185, .115][an]; n = v3(math.sin(t) * math.cos(a * R2), math.sin(t) * math.sin(a * R2), math.cos(t)); p = v3(0, .02, .20) + n * v3(.44, .50, .31)
        if p[2] < .13: continue
        nn = n / v3(.44, .50, .31); nn /= np.linalg.norm(nn); hx = cil(R_, R_ * .72, .024, mistura(casco, 'mostarda', .32), 'polido', 6).rx(math.degrees(math.acos(nn[2]))).rz(math.degrees(math.atan2(nn[1], nn[0])) + 90); q.append(hx.mv(*(p - nn * .004)))
    g = g + soma(q) + _olho(-.075, -.745, .375, .018) + _olho(.075, -.745, .375, .018); g.cabeca = v3(0, -.67, .34); g.topo = v3(0, .02, .51); return g

def caracol(cor='#d9b98a', casco='#b5533c', c2='creme', res=.014):
    pt = [corda([(0, .50, .03), (0, .2, .06), (0, -.25, .075), (0, -.42, .13), (0, -.50, .26)], [.02, .085, .10, .095, .085], cor, .04)]
    for s in (-1, 1): pt += [cp((s * .035, -.52, .32), (s * .09, -.60, .50), .02, .013, cor, .012), cp((s * .03, -.57, .25), (s * .06, -.65, .22), .014, .008, cor, .01)]
    g = corpo(pt, res, 'polido', .005) + soma([esfera(.028, 'preto', 'polido', 12).mv(s * .09, -.605, .51) for s in (-1, 1)])
    # concha em espiral
    t = np.linspace(0, 1, 90); an = t * 3.1 * 2 * math.pi; rr = .30 * np.exp(-(1 - t) * 2.3) + .004; pts = np.stack([.10 * (1 - t) * 1.0, np.sin(an + 2.0) * rr, np.cos(an + 2.0) * rr], 1); ra = rr * .52 + .006
    T_ = tubo(pts, list(ra), casco, 'polido', 18); T_.pinta(lambda V, C: np.where((((np.arctan2(V[:, 1], V[:, 2]) * 9 / math.pi) % 2) < .55)[:, None], lin(c2), C))
    B_ = T_.copia().mat(np.diag([-1., 1, 1])); g = g + (T_ + B_).mv(0, .06, .36); g.topo = v3(0, .05, .78); return g

def baleia(cor='#33507e', cb='#e9e2d0', res=.034):
    """~6 de comprimento, cabeça em -y"""
    pt = [el((0, -.6, 0), (.95, 2.1, .88), cor), cp((0, 1.0, .05), (0, 3.0, .50), .60, .15, cor, .5), el((.60, 3.45, .72), (.72, .36, .075), cor, .22, (6, -12, 28)), el((-.60, 3.45, .72), (.72, .36, .075), cor, .22, (6, 12, -28)), el((1.12, -.9, -.45), (.72, .30, .09), cor, .2, (10, 32, -28)), el((-1.12, -.9, -.45), (.72, .30, .09), cor, .2, (10, -32, 28)), el((0, 1.5, .62), (.05, .30, .18), cor, .12, (-20, 0, 0)), tinta(el((0, -.75, -.72), (.92, 2.15, .52), cb, .10))]
    g = corpo(pt, res, 'polido', .01); r = []
    for k in range(7):    # sulcos da barriga
        a = (k - 3) * .19; y = np.linspace(-2.45, .2, 14); q = np.sqrt(np.clip(1 - ((y + .6) / 2.1) ** 2, 0, 1)); r.append(tubo(np.stack([np.sin(a * 1.6) * .95 * q, y, -np.cos(a * 1.6) * .88 * q - .002], 1), .012, 'pedra', n=5))
    g = g + soma(r) + soma([esfera(.075, 'preto', 'polido', 14).mv(s * .79, -1.85, .02) + esfera(.02, 'branco', 'luzf', 8).mv(s * .85, -1.89, .05) for s in (-1, 1)])
    g.topo = v3(0, -.6, .88); return g

def peixe(cor='laranja', cb='creme', veu=1., res=.012, listra=None):
    """~1 de comprimento, cabeça em -y"""
    pt = [el((0, -.08, 0), (.115, .27, .175), cor), cp((0, .10, 0), (0, .28, .01), .10, .035, cor, .07), tinta(el((0, -.12, -.14), (.1, .25, .08), cb, .06))]
    if listra: pt += [tinta(el((0, y, 0), (.2, .028, .25), listra, .008)) for y in (-.16, .02, .16)]
    g = corpo(pt, res, 'polido', .006)
    def nad(cont, dx=0, on=.03): 
        s = chapa(curva(cont, 5, True), .012, cor, 'folha', .003).ry(-90)       # (x,y)->(z,y)
        return s.mat(np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1.]])).deforma(lambda V: V + np.stack([on * np.sin(V[:, 1] * 14 + V[:, 2] * 7) * np.clip(np.abs(V[:, 1] - .1) * 2, 0, 1), 0 * V[:, 0], 0 * V[:, 0]], 1))
    v = .55 + .45 * veu
    g = g + nad([(.0, .24), (.10, .36), (.26 * v, .58 * v), (.10, .55 * v), (.0, .50 * v), (-.12, .57 * v), (-.26 * v, .60 * v), (-.09, .36)]) + nad([(.14, -.20), (.27 * v, -.10), (.28 * v, .08), (.17, .16), (.08, .15)]) + nad([(-.13, -.02), (-.23 * v, .10), (-.18, .20), (-.06, .16)])
    for s in (-1, 1): g = g + chapa(curva([(0, 0), (.10, .02), (.17, .11), (.09, .13), (.02, .07)], 4, True), .01, clarear(cor, .15), 'folha', .003).rx(-35).rz(-20).mat(np.diag([s, 1., 1])).mv(s * .10, -.12, -.05) + esfera((.018, .032, .032), 'branco', 'polido', 12).mv(s * .088, -.24, .035) + esfera((.012, .018, .018), 'preto', 'polido', 10).mv(s * .102, -.245, .036)
    return g

def polvo(cor='#c4507a', cb='rosinha', n=8, aberto=1., rnd=None, res=.02, alca=None):
    rnd = rnd or np.random.RandomState(4); pt = [el((0, .04, .62), (.27, .30, .33), cor), el((0, -.02, .34), (.20, .19, .16), cor, .10)]; pontas = []
    for i in range(n):
        a = (i + .5) / n * 2 * math.pi; d = v3(math.cos(a), math.sin(a), 0); L_ = .95 * aberto * rnd.uniform(.85, 1.15); tw = rnd.uniform(-.8, .8); p = v3(0, 0, .28); pts = [p + d * .10]
        for k in range(1, 10): t = k / 9; q = np.array([math.cos(a + tw * t * t), math.sin(a + tw * t * t), 0]); pts.append(v3(0, 0, .28 * (1 - min(1, t * 1.8)) + .05 + .10 * math.sin(t * 7 + i) * t) + q * (.10 + L_ * t))
        pt += [corda(pts, [.085, .07, .05, .03, .012], cor, .05, .015)]; pontas.append(pts[-1])
        pt += [tinta(corda([x - v3(0, 0, .05) for x in pts], [.045, .012], cb)[0])]
    g = corpo(pt, res, 'polido', .008) + soma([esfera((.055, .035, .06), 'branco', 'polido', 14).mv(s * .115, -.18, .46) + esfera((.034, .02, .022), 'preto', 'polido', 12).mv(s * .115, -.212, .455) for s in (-1, 1)]); g.pontas = pontas; return g

def agua_viva(cor='rosa', n=9, h=1.2, brilho=True, rnd=None):
    rnd = rnd or np.random.RandomState(2); g = 12; ph = np.linspace(0, 2 * math.pi, 73); th = np.linspace(0, 1, 14); T_, PH = np.meshgrid(th, ph, indexing='ij'); on = np.abs(np.sin(PH * g / 2)) * T_ ** 3
    R_ = .42 * np.sin(T_ * 1.75) * (1 + .05 * on); Z = .34 * np.cos(T_ * 1.75) + .05 * on; C1 = lin(cor); C = C1 * (1 - T_[..., None] * .0) * (1.0) + (T_[..., None] ** 6) * .25
    s = grade(R_ * np.cos(PH), R_ * np.sin(PH), Z, C, 'geleia') + esfera((.25, .25, .15), clarear(cor, .5), 'luzf' if brilho else 'cera', 18).mv(0, 0, .08)
    for i in range(n):
        a = i / n * 2 * math.pi; r0 = .30; L_ = h * rnd.uniform(.7, 1.15); f = rnd.uniform(0, 6); pts = [(math.cos(a) * r0 * (1 - .25 * t) + .06 * math.sin(t * 8 + f) * t, math.sin(a) * r0 * (1 - .25 * t) + .06 * math.cos(t * 7 + f) * t, -.02 - L_ * t) for t in np.linspace(0, 1, 14)]
        s = s + tubo(pts, [.013, .009, .003], clarear(cor, .35), 'geleia', 6, liso=2)
    for i in range(4):
        a = i / 4 * 2 * math.pi + .5; f = rnd.uniform(0, 6); t = np.linspace(0, 1, 40); L_ = h * .75; x = math.cos(a) * .12 + .05 * np.sin(t * 9 + f) * t; y = math.sin(a) * .12 + .05 * np.cos(t * 8 + f) * t; w = .06 * (1 - t * .7) * (1 + .5 * np.sin(t * 40)); z = -t * L_
        s = s + grade(np.stack([x - w, x + w]), np.stack([y, y + .02 * np.sin(t * 40)]), np.stack([z, z]), clarear(cor, .55), 'geleia')
    return s

def borboleta(cor='laranja', c2='carvao', ab=35, pintas='creme'):
    """~1 de envergadura; ab = abertura das asas em graus acima da horizontal"""
    s = corpo([cp((0, -.13, 0), (0, .16, 0), .028, .014, 'carvao', .01), el((0, -.17, .005), .030, 'carvao', .01)], .007, 'pelo'); 
    for sg in (-1, 1):
        s = s + tubo([(sg * .01, -.19, .01), (sg * .05, -.28, .05), (sg * .10, -.33, .06)], [.004, .003, .003], 'carvao', n=5, liso=4) + esfera(.008, 'carvao', n=8).mv(sg * .10, -.33, .06)
        w1 = curva([(.02, -.10), (.16, -.30), (.38, -.40), (.50, -.33), (.44, -.14), (.30, .0), (.02, .02)], 6, True); w2 = curva([(.02, .0), (.24, .0), (.38, .10), (.34, .26), (.20, .34), (.10, .22), (.02, .10)], 6, True); A = P()
        for w, k in ((w1, 1.), (w2, .82)):
            cen = w.mean(0); q = chapa(w, .008, c2, 'folha', .002) + chapa((w - cen) * .82 + cen, .012, lin(cor) * k, 'folha', .002).mv(0, 0, -.002)
            A = A + q
        A = A + soma([cil(r, r, .015, pintas, 'folha', 14).mv(x, y, -.0035) for x, y, r in ((.36, -.29, .035), (.43, -.25, .018), (.25, .20, .035), (.17, .26, .016), (.30, .12, .016))])
        s = s + A.ry(-ab).mat(np.diag([sg, 1., 1]))
    return s

def sapo(cor='#5f9a4a', coroa=False):
    pt = [el((0, .05, .16), (.19, .21, .155), cor), el((0, -.10, .25), (.165, .14, .11), cor, .06), tinta(el((0, -.16, .13), (.15, .13, .12), 'limao', .04)), tinta(el((0, -.235, .225), (.12, .03, .008), 'mata', .008))]
    for s in (-1, 1): pt += [el((s * .085, -.13, .35), .048, cor, .02), el((s * .20, .12, .10), (.075, .15, .09), cor, .03), cp((s * .22, .0, .025), (s * .27, -.12, .015), .03, .022, cor, .02), cp((s * .13, -.12, .12), (s * .15, -.22, .02), .035, .024, cor, .02)]
    g = corpo(pt, .011, 'polido', .005) + soma([esfera(.036, 'ambar', 'polido', 14).mv(s * .09, -.155, .36) + esfera((.022, .014, .012), 'preto', 'polido', 10).mv(s * .092, -.185, .362) for s in (-1, 1)]); g.topo = v3(0, -.10, .37); return g

def girafa(cor='#e0ac52', res=.022):
    r = np.random.RandomState(3); pt = [cp((0, .35, 1.05), (0, -.25, 1.18), .24, .26, cor), corda([(0, -.40, 1.28), (0, -.55, 1.8), (0, -.62, 2.35)], [.17, .11, .085], cor, .10, .03), el((0, -.70, 2.45), (.10, .15, .105), cor, .05), cp((0, -.80, 2.42), (0, -.95, 2.36), .072, .058, 'creme', .03)]
    for s in (-1, 1):
        for y in (-.32, .42): pt += [cp((s * .13, y, 1.0), (s * .13, y, .5), .085, .055, cor, .04), cp((s * .13, y, .5), (s * .13, y, .06), .05, .045, cor, .01), el((s * .13, y - .01, .05), (.055, .065, .05), 'nogueira', .01)]
        pt += [cp((s * .035, -.66, 2.53), (s * .045, -.64, 2.68), .018, .016, cor, .01), el((s * .045, -.64, 2.70), .026, 'nogueira', .005), cp((s * .09, -.62, 2.50), (s * .21, -.60, 2.55), .03, .015, cor, .01)]
    pt += [corda([(0, .58, 1.1), (0, .66, .8), (0, .66, .6)], [.03, .015, .03], cor, .02)]
    for i in range(70):
        t = r.rand(); a = r.uniform(0, 6.28)
        if t < .5: y = r.uniform(-.45, .5); p = (math.cos(a) * .25, y, 1.12 + math.sin(a) * .25)
        else: k = r.rand(); p = (math.cos(a) * .12, -.42 - .2 * k + math.sin(a) * .13, 1.35 + k * .95)
        pt += [tinta(el(p, r.uniform(.05, .085) * (1 if t < .5 else .7), '#a0572a', .012))]
    g = corpo(pt, res, 'pelo', .006) + _olho(-.085, -.76, 2.49, .02) + _olho(.085, -.76, 2.49, .02); g.cabeca = v3(0, -.7, 2.45); g.dorso = v3(0, 0, 1.4); return g

def dragao(cor='#4d7f5a', cb='#d8c27a', res=.03):
    """dragão comprido, dormindo ou andando em curva; ~4 de comprimento"""
    t = np.linspace(0, 1, 40); y = -2 + 4 * t; x = .55 * np.sin(t * 5.2); z = .35 + .06 * np.sin(t * 9); ra = np.interp(t, [0, .1, .3, .6, 1], [.18, .16, .30, .24, .02]); pts = np.stack([x, y, z * np.interp(t, [0, .12, .3, .6, 1], [2.6, 2.0, 1., .8, .25])], 1)
    pt = [corda(pts, list(ra), cor, .02, .02), tinta(corda(pts - v3(0, 0, .16), [.1, .1, .22, .16, .01], cb, .05)[8])]; H = pts[0]
    pt += [el(H + v3(0, -.12, .06), (.20, .26, .17), cor, .05), cp(H + v3(0, -.30, .0), H + v3(0, -.56, -.05), .13, .085, cor, .05)]
    for s in (-1, 1): pt += [cp(H + v3(s * .10, .05, .18), H + v3(s * .20, .34, .40), .045, .01, 'marfim', .01), el(H + v3(s * .06, -.62, .02), .035, cor, .02), cp(pts[13] + v3(s * .2, 0, -.05), pts[13] + v3(s * .32, -.08, -.30), .10, .06, cor, .04), cp(pts[24] + v3(s * .17, 0, -.05), pts[24] + v3(s * .30, -.08, -.20), .09, .06, cor, .04)]
    g = corpo(pt, res, 'polido', .01); g = g + soma([chapa([(-.1, 0), (.1, 0), (.02, .18)], .03, 'coral', 'folha', .005).rx(90).rz(90).esc(max(.25, ra[i] * 3.2)).mv(*(pts[i] + v3(0, 0, ra[i] * .92))) for i in range(3, 37, 2)])
    g = g + soma([_olho(H[0] + s * .15, H[1] - .22, H[2] + .14, .04, 'ambar') + _olho(H[0] + s * .165, H[1] - .245, H[2] + .145, .018, 'preto', False) for s in (-1, 1)]); g.cabeca = H; return g
