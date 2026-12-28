# -*- coding: utf-8 -*-
"""Pessoas das cartas: um boneco com juntas, roupas, cabelos, chapéus e objetos na mão.
Altura de uma criança = 1. O rosto olha para -y (para a câmera); use rz=180 para ficar de costas."""
from nucleo import *

def v3(*a): return np.array(a, float)

def dobra(a, b, l1, l2, polo):
    """posição do cotovelo/joelho entre a e b"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; D = np.linalg.norm(d); mx = (l1 + l2) * .999
    if D > mx: b = a + d / D * mx; d = b - a; D = mx
    x = (l1 * l1 - l2 * l2 + D * D) / (2 * D + 1e-9); h = math.sqrt(max(l1 * l1 - x * x, 0)); u = d / (D + 1e-9)
    p = np.array(polo, float); p = p - u * np.dot(p, u); p /= np.linalg.norm(p) + 1e-9
    return a + u * x + p * h, b

# cada pose: quadril, peito, cabeça, mão esq (x<0), mão dir (x>0), pé esq, pé dir
POSES = dict(
    parado=((0, 0, .42), (0, 0, .64), (0, -.01, .87), (-.19, -.04, .40), (.19, -.04, .40), (-.065, 0, .05), (.065, 0, .05)),
    maos_costas=((0, 0, .42), (0, 0, .64), (0, -.03, .87), (-.05, .15, .43), (.05, .15, .43), (-.065, 0, .05), (.065, 0, .05)),
    andando=((0, 0, .41), (0, -.03, .63), (0, -.06, .86), (-.17, .13, .42), (.17, -.16, .46), (-.06, -.17, .07), (.06, .17, .08)),
    correndo=((0, 0, .43), (0, -.09, .64), (0, -.16, .86), (-.16, -.24, .60), (.17, .20, .52), (-.06, .26, .26), (.06, -.18, .10)),
    bracos=((0, 0, .42), (0, 0, .64), (0, .02, .87), (-.27, -.03, .93), (.27, -.03, .93), (-.08, 0, .05), (.08, 0, .05)),
    abertos=((0, 0, .42), (0, 0, .64), (0, 0, .87), (-.37, -.03, .66), (.37, -.03, .66), (-.08, 0, .05), (.08, 0, .05)),
    apontando=((0, 0, .42), (0, 0, .64), (0, .0, .87), (-.19, -.02, .40), (.30, -.16, .82), (-.07, 0, .05), (.07, .02, .05)),
    acenando=((0, 0, .42), (0, 0, .64), (.01, 0, .87), (-.19, -.03, .40), (.27, -.05, .95), (-.07, 0, .05), (.07, 0, .05)),
    segurando=((0, 0, .42), (0, 0, .64), (0, -.02, .87), (-.10, -.24, .58), (.10, -.24, .58), (-.065, 0, .05), (.065, 0, .05)),
    oferecendo=((0, 0, .42), (0, -.03, .64), (0, -.05, .87), (-.12, -.32, .60), (.12, -.32, .60), (-.065, 0, .05), (.065, .03, .05)),
    lanterna=((0, 0, .42), (0, 0, .64), (0, -.02, .87), (-.19, -.02, .40), (.20, -.24, .66), (-.07, 0, .05), (.07, -.03, .05)),
    guarda=((0, 0, .42), (0, 0, .64), (0, -.01, .87), (-.19, -.03, .40), (.15, -.12, .66), (-.065, 0, .05), (.065, 0, .05)),
    sentado=((0, 0, .06), (0, .0, .29), (0, -.02, .52), (-.16, -.12, .10), (.16, -.12, .10), (-.07, -.28, -.24), (.07, -.28, -.24)),
    sentado_chao=((0, 0, .08), (0, .02, .30), (0, .0, .53), (-.11, -.26, .22), (.11, -.26, .22), (-.07, -.34, .05), (.07, -.34, .05)),
    abracado=((0, 0, .08), (0, .03, .30), (0, -.03, .51), (-.05, -.28, .20), (.05, -.28, .20), (-.06, -.25, .05), (.06, -.25, .05)),
    lendo=((0, 0, .08), (0, .03, .30), (0, -.03, .52), (-.10, -.25, .26), (.10, -.25, .26), (-.12, -.34, .05), (.12, -.34, .05)),
    ajoelhado=((0, .04, .24), (0, 0, .46), (0, -.04, .69), (-.13, -.22, .28), (.13, -.22, .28), (-.07, .22, .05), (.07, .22, .05)),
    curvado=((0, .06, .42), (0, -.10, .60), (0, -.24, .77), (-.14, -.32, .42), (.14, -.32, .42), (-.07, .02, .05), (.07, .02, .05)),
    puxando=((0, .08, .37), (0, .20, .57), (0, .22, .80), (-.05, -.20, .56), (.06, -.10, .54), (-.08, -.16, .05), (.08, .08, .05)),
    empurrando=((0, .08, .38), (0, -.06, .58), (0, -.12, .80), (-.12, -.36, .62), (.12, -.36, .62), (-.07, -.05, .05), (.07, .30, .06)),
    subindo=((0, 0, .44), (0, -.05, .66), (0, -.03, .89), (-.13, -.18, .93), (.13, -.18, .74), (-.08, -.14, .22), (.08, -.05, .03)),
    dancando=((0, 0, .44), (.02, 0, .66), (.04, 0, .89), (-.30, -.04, .84), (.32, -.02, .60), (-.02, 0, .05), (.20, .12, .20)),
    caindo=((0, 0, .42), (0, -.05, .62), (0, -.04, .85), (-.30, -.06, .86), (.30, .0, .80), (-.12, -.18, .16), (.14, .10, .10)),
    remando=((0, 0, .08), (0, .03, .30), (0, -.0, .53), (-.13, -.24, .30), (.13, -.24, .30), (-.07, -.32, .06), (.07, -.32, .06)),
    pescando=((0, 0, .06), (0, .0, .29), (0, -.02, .52), (-.05, -.20, .20), (.08, -.22, .24), (-.07, -.28, -.24), (.07, -.28, -.24)),
    tocando=((0, 0, .42), (0, 0, .64), (0, -.02, .87), (-.05, -.17, .76), (.10, -.18, .74), (-.065, 0, .05), (.065, 0, .05)),
    pensando=((0, 0, .06), (0, -.02, .29), (0, -.07, .51), (-.10, -.20, .10), (.03, -.19, .40), (-.07, -.28, -.24), (.07, -.28, -.24)),
    ouvindo=((0, 0, .42), (0, -.03, .64), (.03, -.05, .86), (-.19, -.03, .40), (.15, -.09, .86), (-.065, 0, .05), (.065, 0, .05)),
    voando=((0, .30, .30), (0, .08, .36), (0, -.14, .42), (-.12, -.40, .42), (.12, -.40, .42), (-.06, .66, .30), (.06, .66, .26)),
    deitado=((0, .30, .10), (0, .08, .11), (0, -.14, .13), (-.22, .10, .05), (.22, .10, .05), (-.07, .68, .06), (.07, .68, .06)),
)

def gente(pose='parado', casaco='vermelho', calca='marinho', botas='nogueira', pele='pele2', cabelo='curto', ccab='cab_cast', chapeu=None, cchap='carvao', cachecol=None, capa=None,
          vestido=False, barba=None, mochila=None, item=None, citem='ambar', adulto=False, rosto=True, luvas=None, gola=None, vento=(.0, .3, .0), barra=None, res=.0115, **aj):
    H, Q, B, mE, mD, pE, pD = [v3(*a) for a in POSES[pose]]
    for k, d in aj.items():   # ajustes finos: maoD=(dx,dy,dz) etc.
        if k == 'maoD': mD = mD + d
        elif k == 'maoE': mE = mE + d
        elif k == 'peD': pD = pD + d
        elif k == 'peE': pE = pE + d
        elif k == 'cab': B = B + d
    hr = .118 if adulto else .135; deit = pose in ('voando', 'deitado')
    up = (Q - H) / np.linalg.norm(Q - H)       # eixo do tronco
    sent = pose.startswith('sent') or pose in ('abracado', 'lendo', 'remando', 'pescando', 'pensando')
    fr = v3(0, -1, 0) if not deit else v3(0, 0, -1)
    sE, sD = Q + v3(-.092, 0, 0) + up * .03, Q + v3(.092, 0, 0) + up * .03; qE, qD = H + v3(-.055, 0, 0), H + v3(.055, 0, 0)
    cE, mE = dobra(sE, mE, .165, .155, (-.6, .5, -.5) if not deit else (-1, 0, 0)); cD, mD = dobra(sD, mD, .165, .155, (.6, .5, -.5) if not deit else (1, 0, 0))
    jE, pE = dobra(qE, pE, .20, .20, fr + v3(-.12, 0, .1 if sent else 0)); jD, pD = dobra(qD, pD, .20, .20, fr + v3(.12, 0, .1 if sent else 0))
    ps = lin(pele); cl = ou(luvas, pele); pt = []
    # tronco: casaco ou vestido, com a barra cortada reta
    bar = barra
    if vestido:
        if sent: pt += [cp(Q, H, .10, .15, casaco, .02), cp(H, (jE + jD) / 2, .15, .13, casaco, .05), cp(H, (jE + jD) / 2 * .3 + (pE + pD) / 2 * .7, .13, .12, casaco, .05)]
        else:
            base = H - up * .24; pt += [cp(Q, H, .092, .118, casaco, .02), cp(H + up * .04, base, .112, .215, casaco, .05)]
            pt += [menos(el(base - up * .20, (.30, .30, .20) if not deit else (.30, .20, .30), casaco, .01))]
    elif sent:
        pt += [cp(Q, H, .105, .135, casaco, .02), cp(qE, qE + (jE - qE) * .55, .078, .070, casaco, .03), cp(qD, qD + (jD - qD) * .55, .078, .070, casaco, .03)]
    else:
        base = H - up * .13; pt += [cp(Q, H, .103, .122, casaco, .02), cp(H + up * .02, base, .122, .165, casaco, .04)]
        pt += [menos(el(base - up * .155, (.26, .26, .16) if not deit else (.26, .16, .26), casaco, .008))]
    pt += [el(Q + up * .035, (.115, .085, .07) if not deit else (.115, .07, .085), casaco, .05)]
    # pernas e botas
    lp = casaco if vestido and False else calca
    for q, j, p in ((qE, jE, pE), (qD, jD, pD)):
        pt += [cp(q, j, .062, .052, lp, .02), cp(j, p, .05, .042, lp, .01)]
        pf = v3(0, -1, 0) if not deit else v3(0, .5, -.8); d = p - j; d /= np.linalg.norm(d) + 1e-9
        pt += [cp(p - d * .07, p + d * .0, .052, .05, botas, .004), cp(p, p + pf * .065 - v3(0, 0, .008), .05, .044, botas, .02)]
    # braços
    for s, c_, m in ((sE, cE, mE), (sD, cD, mD)):
        d = (m - c_) / (np.linalg.norm(m - c_) + 1e-9)
        pt += [cp(s, c_, .052, .045, casaco, .03), cp(c_, m - d * .028, .045, .047, casaco, .012), el(m + d * .012, .036, cl, .006)]
        if bar: pt += [cp(m - d * .032, m - d * .022, .05, .05, bar, .004)]
    # pescoço e cabeça
    pt += [cp(Q + up * .06, B, .045, .05, pele, .02), el(B, (hr * .93, hr * .95, hr), pele, .01)]
    if gola: pt += [tr(Q + up * .10, .06, .028, gola, .004, (0, 0, 0) if not deit else (90, 0, 0))]
    N = B
    olha = v3(0, -1, 0) if pose != 'deitado' else v3(0, 0, 1); lado = v3(1, 0, 0); cim = v3(0, 0, 1) if pose != 'deitado' else v3(0, 1, 0)
    if pose == 'deitado': cim = v3(0, -1, 0)
    def cab(x, y, z): return N + lado * x * hr - olha * y * hr + cim * z * hr     # coordenadas da cabeça: y<0 frente
    pt += [el(cab(-.93, .05, -.08), hr * .2, pele, .01), el(cab(.93, .05, -.08), hr * .2, pele, .01), el(cab(0, -.98, -.12), hr * .13, pele, .012)]
    if rosto:
        pt += [tinta(el(cab(-.55, -.78, -.28), hr * .22, mistura(pele, '#e2503c', .42), hr * .3)), tinta(el(cab(.55, -.78, -.28), hr * .22, mistura(pele, '#e2503c', .42), hr * .3))]
        pt += [el(cab(-.34, -.89, .06), (hr * .085, hr * .07, hr * .12), 'preto', .001), el(cab(.34, -.89, .06), (hr * .085, hr * .07, hr * .12), 'preto', .001)]
        pt += [tinta(el(cab(0, -.93, -.42), (hr * .2, hr * .2, hr * .035), '#8a3a34', .008))]
    if barba:
        pt += [el(cab(0, -.55, -.62), (hr * .62, hr * .48, hr * .62), barba, .015), el(cab(0, -.62, -1.15), (hr * .36, hr * .3, hr * .5), barba, .03), el(cab(-.25, -.98, -.28), (hr * .3, hr * .12, hr * .1), barba, .01, (0, 15, 0)), el(cab(.25, -.98, -.28), (hr * .3, hr * .12, hr * .1), barba, .01, (0, -15, 0))]
    # cabelo
    hc = ccab
    if cabelo != 'careca' and chapeu not in ('capuz', 'astronauta', 'escafandro', 'elmo', 'orelhas'):
        pt += [el(cab(0, .17, .20), (hr * 1.05, hr * 1.02, hr * .97), hc, .004)]
        if chapeu not in ('gorro', 'aba', 'palha', 'bone', 'coco', 'cartola'): pt += [el(cab(-.30, -.50, .74), (hr * .62, hr * .46, hr * .34), hc, .05, (20, 22, 12)), el(cab(.36, -.48, .74), (hr * .56, hr * .46, hr * .34), hc, .05, (20, -26, -12))]
        if cabelo == 'longo': pt += [el(cab(0, .45, -.55), (hr * 1.0, hr * .62, hr * 1.15), hc, .05), el(cab(-.82, .02, -.55), (hr * .25, hr * .4, hr * .9), hc, .04), el(cab(.82, .02, -.55), (hr * .25, hr * .4, hr * .9), hc, .04)]
        if cabelo == 'chanel': pt += [el(cab(0, .3, -.2), (hr * 1.12, hr * .85, hr * .8), hc, .04), el(cab(-.88, -.1, -.3), (hr * .22, hr * .45, hr * .5), hc, .03), el(cab(.88, -.1, -.3), (hr * .22, hr * .45, hr * .5), hc, .03)]
        if cabelo == 'coque': pt += [el(cab(0, .35, 1.25), hr * .42, hc, .02)]
        if cabelo == 'coques': pt += [el(cab(-.7, .15, 1.0), hr * .36, hc, .02), el(cab(.7, .15, 1.0), hr * .36, hc, .02)]
        if cabelo == 'rabo': pt += [corda([cab(0, 1.0, .5), cab(0, 1.55, .35), cab(0, 1.75, -.4), cab(.05, 1.6, -1.0)], [hr * .3, hr * .36, hr * .28, hr * .06], hc, .02)]
        if cabelo == 'trancas':
            for sg in (-1, 1): pt += [corda([cab(sg * .85, .3, -.1), cab(sg * 1.15, .25, -.6), cab(sg * 1.1, .05, -1.2), cab(sg * 1.05, -.05, -1.6)], [hr * .24, hr * .24, hr * .2, hr * .12], hc, .01)]
        if cabelo == 'cachos':
            r_ = np.random.RandomState(3)
            for i in range(26):
                a, b = r_.uniform(0, 6.28), r_.uniform(-.25, 1.4); pt += [el(cab(math.cos(a) * math.cos(b) * 1.02, .2 + math.sin(a) * math.cos(b) * .92, .25 + math.sin(b) * .95), hr * .33, hc, .012)] if not (math.sin(a) * math.cos(b) < -.35 and math.sin(b) < .55) else []
        if cabelo == 'topete': pt += [el(cab(0, -.5, 1.05), (hr * .5, hr * .42, hr * .35), hc, .03)]
    if chapeu == 'capuz':
        pt += [el(cab(0, .2, .14), (hr * 1.2, hr * 1.12, hr * 1.16), cchap, .02), cp(cab(0, .35, 1.0), cab(0, .95, 1.55), hr * .42, hr * .08, cchap, .06), menos(el(cab(0, -.95, -.05), (hr * .82, hr * .62, hr * .9), cchap, .02)), el(cab(0, -.05, -.02), (hr * .86, hr * .92, hr * .92), pele, .0)]
        pt += [el(cab(-.33, -.96, .04), (hr * .085, hr * .07, hr * .12), 'preto', .001), el(cab(.33, -.96, .04), (hr * .085, hr * .07, hr * .12), 'preto', .001)] if rosto else []
    if chapeu == 'orelhas':
        pt += [el(cab(0, .2, .14), (hr * 1.2, hr * 1.12, hr * 1.16), cchap, .02), menos(el(cab(0, -.95, -.05), (hr * .82, hr * .62, hr * .9), cchap, .02)), el(cab(0, -.05, -.02), (hr * .86, hr * .92, hr * .92), pele, .0)]
        for sg in (-1, 1): pt += [cp(cab(sg * .45, .2, 1.1), cab(sg * .7, .3, 2.35), hr * .24, hr * .17, cchap, .03), tinta(el(cab(sg * .6, -.05, 1.8), (hr * .12, hr * .2, hr * .5), 'rosinha', .01))]
        pt += [el(cab(-.33, -.96, .04), (hr * .085, hr * .07, hr * .12), 'preto', .001), el(cab(.33, -.96, .04), (hr * .085, hr * .07, hr * .12), 'preto', .001)] if rosto else []
    if chapeu == 'gorro': pt += [el(cab(0, .1, .42), (hr * 1.1, hr * 1.08, hr * .86), cchap, .004), tr(cab(0, .1, .42), hr * 1.02, hr * .17, clarear(cchap, .25), .003, (-8, 0, 0)), el(cab(0, .15, 1.42), hr * .27, 'creme', .004)]
    if cachecol:
        pt += [tr(Q + up * .115, .075, .038, cachecol, .004, (8, 0, 0) if not deit else (90, 0, 0))]
        vx, vy, vz = vento; a = Q + up * .11 + v3(.04, .07, 0); pt += [corda([a, a + v3(vx * .35, vy * .35 + .03, -.05 + vz * .3), a + v3(vx * .7, vy * .7, -.09 + vz * .7), a + v3(vx, vy, -.10 + vz)], [.034, .036, .036, .028], cachecol, .01)]
    if mochila: pt += [bx(Q + v3(0, .15, -.06), (.10, .055, .12), mochila, .0, .04), bx(Q + v3(0, .205, -.10), (.07, .03, .06), clarear(mochila, .12), .0, .02), corda([Q + v3(-.075, .1, .06), Q + v3(-.085, -.03, .09), Q + v3(-.08, -.108, .0), Q + v3(-.09, -.08, -.10)], .015, mochila, .002), corda([Q + v3(.075, .1, .06), Q + v3(.085, -.03, .09), Q + v3(.08, -.108, .0), Q + v3(.09, -.08, -.10)], .015, mochila, .002)]
    g = corpo(pt, res, 'pano', suave=.004)
    # botões
    if not vestido and not deit and rosto:
        for k in (.0, .075, .15):
            p0 = Q + (H - Q) / np.linalg.norm(H - Q) * k; g = g + esfera(.012, 'latao', 'metal', 8).mv(*(p0 + v3(0, -.108 - k * .1, .02)))
    topo = lambda e=1.: cab(0, .10, .62 if chapeu not in ('coroa',) else .82)
    T = P()
    if chapeu == 'cartola': T = torno([(hr * 1.45, .0), (hr * 1.5, hr * .08), (hr * .92, hr * .12), (hr * .9, hr * .3), (hr * 1.0, hr * 1.5), (hr * .97, hr * 1.55), (0, hr * 1.55)], cchap, 'cetim') + torno([(hr * .94, hr * .14), (hr * .945, hr * .42), (hr * .93, hr * .43)], 'carmim', 'cetim')
    if chapeu == 'coco': T = torno([(hr * 1.35, .0), (hr * 1.4, hr * .1), (hr * .98, hr * .1), (hr * 1.0, hr * .35), (hr * .8, hr * .75), (hr * .4, hr * .95), (0, hr * 1.0)], cchap, 'pano', ang=70)
    if chapeu == 'aba': T = torno([(hr * 1.9, -.02), (hr * 1.92, .0), (hr * 1.0, hr * .14), (hr * .95, hr * .5), (hr * .8, hr * .85), (hr * .3, hr * .95), (0, hr * .85)], cchap, 'pano', ang=60) + torno([(hr * 1.02, hr * .14), (hr * 1.0, hr * .36), (hr * .9, hr * .38)], 'preto', 'pano')
    if chapeu == 'palha': T = torno([(hr * 2.2, -.035), (hr * 2.22, -.02), (hr * 1.02, hr * .14), (hr * .95, hr * .5), (hr * .75, hr * .8), (0, hr * .9)], 'palha', 'papel', ang=60) + torno([(hr * 1.04, hr * .14), (hr * 1.01, hr * .36), (hr * .9, hr * .38)], cchap, 'pano')
    if chapeu == 'pontudo':
        T = torno([(hr * 1.95, -.02), (hr * 1.97, .0), (hr * 1.02, hr * .12), (hr * .8, hr * .8), (hr * .45, hr * 1.9), (hr * .1, hr * 3.0), (0, hr * 3.05)], cchap, 'pano', ang=60).deforma(lambda V: V + np.stack([.0 * V[:, 2], .9 * np.clip(V[:, 2] - hr, 0, 9) ** 2, 0 * V[:, 2]], 1))
        T = T + torno([(hr * 1.04, hr * .12), (hr * .95, hr * .4)], 'ouro', 'pano')
    if chapeu == 'coroa':
        q = np.linspace(0, 2 * math.pi, 97); z = hr * (.30 + .62 * np.abs(((q / (2 * math.pi) * 7) % 1) * 2 - 1) ** 1.3); ra = hr * .95; cc_ = 'ouro' if cchap in ('carvao', None) else cchap
        for f in (1., .95): T = T + grade(np.stack([np.cos(q) * ra * f, np.cos(q) * ra * 1.16 * f]), np.stack([np.sin(q) * ra * f, np.sin(q) * ra * 1.16 * f]), np.stack([np.zeros(97), z]), cc_, 'metal')
        T = T + toro(ra, hr * .08, cc_, 'metal') + soma([esfera(hr * .08, cc_, 'metal', 10).mv(math.cos(w) * ra * 1.17, math.sin(w) * ra * 1.17, hr * .94) for w in np.arange(7) / 7 * 2 * math.pi])
        T = T + soma([esfera(hr * .09, 'carmim', 'polido', 10).mv(math.cos(q) * ra * 1.05, math.sin(q) * ra * 1.05, hr * .22) for q in np.arange(6) * math.pi / 3])
    if chapeu == 'elmo':
        T = corpo([el((0, 0, -.45 * hr), (hr * 1.12, hr * 1.14, hr * 1.2), 'prata'), bx((0, -hr * 1.05, -hr * .42), (hr * .9, hr * .3, hr * .07), 'preto', op=1), bx((0, -hr * 1.05, -hr * .9), (hr * .07, hr * .3, hr * .4), 'preto', op=1)], .009, 'metal') + tubo([(0, 0, hr * .7), (0, .06, hr * 1.4), (0, .16, hr * 1.3), (0, .24, hr * .7)], [.02, .045, .04, .01], 'carmim', 'pelo', liso=5)
    if chapeu == 'astronauta':
        T = esfera(hr * 1.5, '#e8f4ff', 'vidro', 32).mv(0, 0, -hr * .55) + toro(hr * 1.05, hr * .16, 'prata', 'metal').mv(0, 0, -hr * 1.62)
        T = T + corpo([el((0, .02, -hr * .4), (hr * 1.02, hr * 1.0, hr * .95), ccab), menos(el((0, -hr * .9, -hr * .7), (hr * .9, hr * .6, hr * .9)))], .01, 'pelo')
    if chapeu == 'escafandro':
        T = corpo([el((0, 0, -hr * .55), hr * 1.45, 'latao'), menos(el((0, -hr * 1.35, -hr * .55), hr * .8)), menos(el((0, 0, -hr * .55), hr * 1.32))], .009, 'metal') + toro(hr * .82, hr * .1, 'bronze', 'metal').rx(90).mv(0, -hr * 1.22, -hr * .55) + toro(hr * 1.1, hr * .16, 'bronze', 'metal').mv(0, 0, -hr * 1.7)
        T = T + esfera((hr * .8, hr * .2, hr * .8), '#dff2f5', 'vidro').mv(0, -hr * 1.2, -hr * .55)
    if chapeu == 'bone': T = corpo([el((0, 0, -.02), (hr * 1.08, hr * 1.08, hr * .85), cchap), menos(bx((0, 0, -.12), (1, 1, .1))), el((0, -hr * 1.1, 0), (hr * .75, hr * .7, hr * .09), cchap, .02)], .009, 'pano')
    if chapeu == 'flores':
        r_ = np.random.RandomState(4); T = soma([esfera(hr * r_.uniform(.16, .26), ['rosa', 'amarelo', 'branco', 'coral', 'lilas'][i % 5], 'folha', 10).mv(math.cos(q) * hr * 1.02, math.sin(q) * hr * 1.02, r_.uniform(-.01, .01)) for i, q in enumerate(np.arange(16) * math.pi / 8)])
    if chapeu == 'aureola': T = toro(hr * .8, hr * .08, 'chama', 'luz').mv(0, 0, hr * 1.0)
    if chapeu == 'galhada':
        for sg in (-1, 1): T = T + tubo([(sg * .04, 0, 0), (sg * .1, .01, .1), (sg * .2, .0, .18), (sg * .22, -.02, .3)], [.016, .014, .011, .004], 'nogueira', 'casca', 7, liso=4) + tubo([(sg * .1, .01, .1), (sg * .08, -.03, .2)], [.011, .003], 'nogueira', 'casca', 6) + tubo([(sg * .18, 0, .17), (sg * .28, .0, .2)], [.010, .003], 'nogueira', 'casca', 6)
    if T.d:
        if pose == 'deitado': T.rx(-90)
        g = g + T.mv(*topo())
    if capa:
        u = np.linspace(-1, 1, 15); w = np.linspace(0, 1, 16); U, W = np.meshgrid(u, w, indexing='ij'); L = .5 if not sent else .28
        s = Q + up * .07; la = .10 + .16 * W; vx, vy, vz = vento
        X = s[0] + U * la + vx * W ** 1.5 * .8; Y = s[1] + .09 - .10 * U ** 2 * (1 - .4 * W) + W * (.06 + vy * .55) + .022 * np.sin(U * 9) * W; Z = s[2] - W * L + vz * W * .3 + .03 * np.abs(U) ** 2
        g = g + grade(X, Y, Z, capa, 'pano') + grade(X, Y + .012, Z, clarear(capa, .08), 'pano')
    # objetos na mão
    I = P()
    if item: I = objeto_mao(item, citem, mE, mD)
    g = g + I; g.maoD, g.maoE, g.cabeca, g.peito = mD, mE, B, Q
    return g

def objeto_mao(item, cor, mE, mD):
    D = v3(*mD); E = v3(*mE); M = (D + E) / 2
    if item == 'lanterna':
        return (tubo([(0, 0, 0), (0, -.01, -.05)], .005, 'preto', n=6) + torno([(.0, -.05), (.03, -.06), (.05, -.08), (.05, -.085)], 'carvao', 'metal') + cil(.036, .036, .09, 'chama', 'luz').mv(0, 0, -.175) + cil(.05, .05, .015, 'carvao', 'metal').mv(0, 0, -.19) + soma([cil(.004, .004, .09, 'carvao', n=6).mv(.042 * math.cos(a), .042 * math.sin(a), -.175) for a in np.arange(4) * math.pi / 2 + .7])).mv(*D)
    if item == 'guarda': return guarda_chuva(cor, .42).mv(*(D + v3(0, 0, -.12)))
    if item == 'balao': return balao_festa(cor, .62).mv(*D)
    if item == 'baloes': return soma([balao_festa(k, .55 + .12 * (i % 3), dx=math.cos(i * 1.26) * .16, dy=math.sin(i * 1.26) * .14).mv(*D) for i, k in enumerate(['coral', 'amarelo', 'turquesa', 'rosa', 'azul', 'laranja'])])
    if item == 'livro': return livro_aberto(.20, .14, cor).rx(32).mv(*(M + v3(0, -.03, .02)))
    if item == 'cajado': return tubo([(0, 0, -D[2]), (0.01, 0, 0), (0, 0, .35), (.03, 0, .46), (.09, 0, .46), (.10, 0, .39)], .013, 'nogueira', 'madeira', 8, liso=5).mv(*D)
    if item == 'bengala': return tubo([(0, 0, -D[2]), (0, 0, 0), (0, .03, .03), (0, .06, .0)], .012, 'mogno', 'polido', 8, liso=4).mv(*D)
    if item == 'vara': return tubo([(0, .05, -.05), (0, -.5, .45), (0, -.95, .68)], [.012, .008, .003], 'bronze', 'madeira', 7, liso=6).mv(*D)
    if item == 'flor': return (tubo([(0, 0, -.06), (0, 0, .1)], .006, 'verde', n=6) + florzinha(cor, .05).rx(-60).mv(0, 0, .11)).mv(*D)
    if item == 'espada': return (caixa(.022, .008, .42, 'prata', 'metal', b=.003).mv(0, 0, .04) + caixa(.13, .03, .02, 'ouro', 'metal').mv(0, 0, .03) + cil(.013, .013, .08, 'mogno').mv(0, 0, -.05)).mv(*D)
    if item == 'mala': return (caixa(.24, .09, .17, cor, 'cetim', b=.015).mv(0, 0, -.22) + tubo([(-.04, 0, -.05), (-.03, 0, -.01), (.03, 0, -.01), (.04, 0, -.05)], .009, 'nogueira', liso=4, n=7)).mv(*D)
    if item == 'vela': return (cil(.018, .018, .10, 'marfim', 'cera').mv(0, 0, .0) + cil(.05, .055, .012, 'latao', 'metal') + chama_(.05).mv(0, 0, .11)).mv(*D)
    if item == 'carta': return (caixa(.16, .008, .11, 'marfim', 'papel', b=.002) + esfera(.016, 'carmim', 'cera', 10).esc(1, .4, 1).mv(0, -.006, .055)).mv(*(M + v3(0, -.03, -.02)))
    if item == 'pincel': return (tubo([(0, .02, -.10), (0, -.02, .16)], .009, 'latao', 'madeira', 7) + tubo([(0, -.02, .16), (0, -.035, .24)], [.013, .002], cor, 'pelo', 8)).mv(*D)
    if item == 'martelo': return (tubo([(0, 0, -.1), (0, 0, .15)], .01, 'madeira', 'madeira', 7) + caixa(.10, .04, .045, 'chumbo', 'metal').mv(0, 0, .14)).mv(*D)
    if item == 'rede': return (tubo([(0, .03, -.12), (0, -.08, .5)], .009, 'madeira', 'madeira', 7) + toro(.10, .007, 'latao', 'metal', 28, 6).rx(80).mv(0, -.1, .6) + torno([(.10, 0), (.085, -.08), (.05, -.17), (.0, -.21)], 'branco', 'vidrof', 16).rx(-10).mv(0, -.1, .6)).mv(*D)
    if item == 'violino': return violino().esc(.5).rx(-60).rz(35).mv(*(E + v3(.02, -.0, .04))) + tubo([D + v3(-.22, -.1, .06), D + v3(.12, .02, -.02)], .004, 'nogueira', n=5)
    if item == 'flauta': return tubo([E + (E - D) * .6, D + (D - E) * 1.6], .010, 'palha', 'madeira', 8)
    if item == 'presente': return (caixa(.17, .17, .13, cor, 'cetim') + caixa(.175, .03, .135, 'creme', 'cetim') + caixa(.03, .175, .135, 'creme', 'cetim') + laco('creme', .05).mv(0, 0, .135)).mv(*(M + v3(0, -.04, -.02)))
    if item == 'estrela': return chapa(estrela2d(.11, .05), .04, 'chama', 'luzf', .012).rx(90).mv(*(M + v3(0, -.04, .06)))
    if item == 'chave': return chave_().esc(.35).mv(*(D + v3(0, 0, -.12)))
    if item == 'regador': return regador_(cor).esc(.28).rx(0).mv(*(D + v3(-.02, -.05, -.22)))
    if item == 'lupa': return (toro(.06, .009, 'latao', 'metal', 28, 8).rx(90).mv(0, 0, .13) + tubo([(0, 0, -.05), (0, 0, .065)], .011, 'mogno', n=8)).mv(*D)
    if item == 'corda': return tubo([D, E], .01, 'palha', n=6)
    if item == 'espelho': return (toro(.07, .012, 'ouro', 'metal', 28, 8).rx(90).mv(0, 0, .14) + cil(.066, .066, .01, 'prata', 'espelho_', 28).rx(90).mv(0, .005, .14) + tubo([(0, 0, -.05), (0, 0, .07)], .011, 'ouro', 'metal', 8)).mv(*D)
    raise KeyError(item)

# pequenos objetos usados aqui e nos cenários ---------------------------------
def guarda_chuva(cor='carmim', R=.42, cor2=None, aberto=1., cabo=.95):
    g = 8; n = 64; m = 10; th = np.linspace(0, 1, m); ph = np.arange(n + 1) / n * 2 * math.pi; gr = max(1., R / .42)  # engrossa o cabo nos guarda-chuvas grandes
    TH, PH = np.meshgrid(th, ph, indexing='ij'); ond = np.abs(np.sin(PH * g / 2)); r = R * np.sin(TH * 1.35) / math.sin(1.35) * (1 - .06 * (1 - ond) * 0 - .045 * ond * TH); z = R * .78 * (np.cos(TH * 1.35) - math.cos(1.35)) + .035 * R * ond * TH ** 3 * 1.6
    c1, c2 = lin(cor), lin(cor2) if cor2 is not None else lin(cor) * .86; C = np.where((np.floor(PH / (2 * math.pi) * g + 1e-6).astype(int) % 2 == 0)[..., None], c1, c2)
    a = grade(r * np.cos(PH), r * np.sin(PH), z, C, 'pano'); z0 = cabo * R * 1.9
    s = a.mv(0, 0, z0) + grade(r * np.cos(PH) * .985, r * np.sin(PH) * .985, z - .008, C * .7, 'pano').mv(0, 0, z0) + cil(.008 * gr, .002 * gr, .05 * gr, 'carvao').mv(0, 0, z0 + R * .60)
    s = s + soma([tubo([(0, 0, z0 + R * .59), (R * .55 * math.cos(q), R * .55 * math.sin(q), z0 + R * .42), (R * .96 * math.cos(q), R * .96 * math.sin(q), z0 + .02 * gr)], .004 * gr, 'chumbo', n=5, liso=4) for q in np.arange(g) * 2 * math.pi / g])
    return s + tubo([(0, 0, z0 + R * .58), (0, 0, .06 * gr), (0, .01 * gr, .0), (0, .045 * gr, -.025 * gr), (0, .085 * gr, .005 * gr)], .010 * gr, 'nogueira', 'polido', 8, liso=4)

def balao_festa(cor='coral', h=.6, r=.13, dx=0., dy=0.):
    q = tubo([(0, 0, 0), (dx * .3 + .02, dy * .3, h * .35), (dx * .7 - .015, dy * .7, h * .7), (dx, dy, h)], .0028, 'creme', n=5, liso=5)
    return q + torno([(0.0, h), (.02, h + .0), (.012, h + .022), (r * .55, h + r * .55), (r * .95, h + r * 1.25), (r, h + r * 1.7), (r * .82, h + r * 2.3), (r * .45, h + r * 2.65), (0, h + r * 2.75)], cor, 'polido', 28, ang=70).mv(dx, dy, 0)

def florzinha(cor='rosa', r=.05, miolo='amarelo', n=7):
    return soma([esfera((r * .42, r * .72, r * .12), cor, 'folha', 10).mv(0, r * .75, 0).rx(12).rz(i * 360 / n) for i in range(n)]) + esfera((r * .34, r * .34, r * .2), miolo, 'pano', 10).mv(0, 0, r * .05)

def chama_(h=.1, ac='luzF'):
    return torno([(0, 0), (h * .18, h * .12), (h * .24, h * .3), (h * .17, h * .55), (h * .06, h * .85), (0, h)], 'fogo', ac, 14, ang=80) + torno([(0, h * .05), (h * .10, h * .14), (h * .12, h * .28), (h * .06, h * .5), (0, h * .62)], '#fff0b0', ac, 12, ang=80)

def livro_aberto(w=.3, h=.2, cor='carmim', e=.035, folhas=True):
    u = np.linspace(0, 1, 14); z = e * (1.15 * np.sin(np.clip(u * 1.25, 0, 1) * math.pi) ** .7 * .9 + .35 * (1 - u)); s = P()
    for sg in (-1, 1):
        X = np.stack([sg * u * w / 2] * 2); Y = np.stack([np.full(14, -h / 2), np.full(14, h / 2)]); Z = np.stack([z, z]); s = s + grade(X, Y, Z, 'marfim', 'papel')
        # bordas das folhas
        for y0 in (-h / 2, h / 2): s = s + grade(np.stack([sg * u * w / 2] * 2), np.full((2, 14), y0), np.stack([np.zeros(14), z]), 'bege', 'papel')
        s = s + grade(np.array([[sg * w / 2] * 2] * 2), np.array([[-h / 2, h / 2]] * 2), np.array([[0, 0], [z[-1], z[-1]]]), 'bege', 'papel')
        s = s + caixa(w / 2 * 1.05, h * 1.08, e * .22, cor, 'cetim', b=.002).mv(sg * w / 4 * 1.05, 0, -e * .22)
        for k in range(6):
            yy = -h * .36 + k * h * .145; f = .9 if k % 3 else .6; uu = np.linspace(.12, .86 * f, 8); s = s + tubo(np.stack([sg * uu * w / 2, np.full(8, yy), np.interp(uu, u, z) + e * .02], 1), h * .007, 'cinza', n=4) if folhas else s
    return s

def lacao(cor='creme', r=.5):
    """laço cheio de presente, base em z=0, ~2.2r de largura"""
    L_ = [el((s * r * .60, 0, r * .42), (r * .56, r * .24, r * .36), cor, .0, (0, s * 16, 0)) for s in (-1, 1)] + [menos(el((s * r * .70, 0, r * .45), (r * .30, r * .6, r * .15), cor, .0, (0, s * 16, 0))) for s in (-1, 1)]
    return corpo(L_ + [el((0, 0, r * .28), (r * .20, r * .26, r * .22), escurecer(cor, .12), .02)], r * .035, 'cetim') + soma([tubo([(0, -r * .05, r * .2), (s * r * .35, -r * .3, r * .02), (s * r * .75, -r * .55, -r * .28)], [r * .10, r * .16, r * .20], escurecer(cor, .08), 'cetim', 10, liso=5, chato=.22) for s in (-1, 1)])
def gravata(cor='creme', r=.2):
    """laço chato de rabo de pipa"""
    return soma([chapa([(0, r * .10), (s * r, r * .55), (s * r * .9, 0), (s * r, -r * .55), (0, -r * .10)][::s], r * .14, cor, 'pano', r * .03).rx(90).mv(0, r * .07, 0) for s in (-1, 1)]) + esfera(r * .17, escurecer(cor, .2), 'pano', 10)
def laco(cor='creme', r=.08):
    return soma([toro(r * .55, r * .16, cor, 'cetim', 20, 8).esc(1, .62, 1).rx(90).mv(sg * r * .55, 0, r * .4) for sg in (-1, 1)]) + esfera(r * .24, cor, 'cetim', 10).mv(0, 0, r * .2) + soma([tubo([(0, 0, r * .1), (sg * r * .5, -r * .3, r * .06), (sg * r, -r * .8, r * .02)], r * .13, cor, 'cetim', 6, liso=3, chato=.4) for sg in (-1, 1)])

def chave_(cor='ouro', ac='metal'):
    """chave antiga em pé, 1 de altura"""
    s = cil(.035, .035, .62, cor, ac, 16).mv(0, 0, .02) + esfera(.048, cor, ac, 16).mv(0, 0, .02) + toro(.05, .02, cor, ac, 20, 8).mv(0, 0, .62) + toro(.045, .016, cor, ac, 20, 8).mv(0, 0, .56)
    s = s + toro(.085, .026, cor, ac, 28, 10).rx(90).mv(0, 0, .90) + toro(.075, .024, cor, ac, 28, 10).rx(90).mv(-.105, 0, .755) + toro(.075, .024, cor, ac, 28, 10).rx(90).mv(.105, 0, .755) + esfera(.045, cor, ac, 14).mv(0, 0, .79) + cil(.030, .028, .18, cor, ac, 16).mv(0, 0, .62)
    d = [(0, .06), (.17, .06), (.17, .115), (.12, .115), (.12, .145), (.17, .145), (.17, .20), (.09, .20), (.09, .235), (0, .235)]
    return s + chapa(d, .045, cor, ac, .006).rx(90).mv(0, .022, 0)

def regador_(cor='turquesa', ac='cetim'):
    s = torno([(0, 0), (.30, 0), (.34, .03), (.31, .50), (.33, .53), (.30, .55), (.27, .50), (.27, .1), (0, .1)], cor, ac)
    s = s + tubo([(.28, 0, .12), (.5, 0, .22), (.72, 0, .56)], [.085, .06, .042], cor, ac, 14, liso=6) + torno([(0, 0), (.045, 0), (.12, .10), (.125, .12), (0, .13)], cor, ac, 20).ry(45).mv(.70, 0, .53)
    return s + tubo([(-.30, 0, .10), (-.52, 0, .20), (-.52, 0, .42), (-.30, 0, .46)], .028, cor, ac, 10, liso=6) + tubo([(-.2, 0, .52), (-.12, 0, .76), (.12, 0, .76), (.2, 0, .52)], .024, cor, ac, 10, liso=6)

def violino(cor='mogno'):
    a = np.linspace(0, 2 * math.pi, 60, endpoint=False); y = np.cos(a) * .36; x = np.sin(a) * (.17 + .035 * np.cos(a) * -1) * (1 - .38 * np.exp(-((y - .02) / .10) ** 2))
    s = chapa(np.stack([x, y], 1), .07, cor, 'polido', .02) + caixa(.05, .46, .03, 'preto', 'polido').mv(0, .42, .07) + caixa(.045, .35, .05, 'nogueira', 'polido').mv(0, .52, .02) + esfera(.045, 'nogueira', 'polido', 12).mv(0, .72, .04)
    return s + soma([tubo([(k * .009, -.28, .09), (k * .009, .68, .105)], .002, 'prata', n=4) for k in (-1.5, -.5, .5, 1.5)]) + caixa(.09, .015, .03, 'palha').mv(0, -.06, .068) + soma([tubo([(q * .07, -.13, .073), (q * .055, -.06, .073), (q * .07, 0, .073)], .005, 'preto', n=5, liso=3) for q in (-1, 1)])
