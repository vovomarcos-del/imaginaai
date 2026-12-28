# -*- coding: utf-8 -*-
"""Cartas 60 a 84."""
from gerar import cena
from cenario import *
from bichos import *
from gente import *

@cena(60)  # coroa + olho: a coroa que vigia
def _(c):
    c.camera((0, -10, 1.0), (0, 0, 2.9), 54); clima(c, 'pessego', chave=(-118, 34)); terreno(c, relevo(1.5, plano=6), '#e0a07a', '#c47c5e'); coroa(2.3, pontas=7, forro='vinho').poe(.1, 3.4, .72); q = RS(1); ks = ['turquesa', 'ambar', 'cobalto', 'verde', 'violeta', 'carmim', 'ciano']
    for i in range(7): a = i / 7 * 2 * math.pi; x, y = math.cos(a) * 2.78, math.sin(a) * 2.78; olho(.42, ks[i], None).rx(q.uniform(0, 14)).rz(x * 8 + q.uniform(-14, 14)).poe(.1 + x, 3.4 + y, 3.78)
    gente('parado', 'cobalto', chapeu='palha', cchap='palha').poe(-1.5, -1.5, 0, rz=155); bando(7, c.rnd, ((-5, 5), (12, 18), (6, 9)), cor='nogueira').poe(); nuvens3d(c, [(-6, 18, 6, 6), (6, 20, 8, 6)])

@cena(61)  # barco + pena: escrever a viagem no mar
def _(c):
    c.camera((-1, -9.5, 2.6), (.1, 0, 2.2), 50); clima(c, 'menta', chave=(-112, 38)); mar(c, '#3fa08f', 'marcalmo'); barco_papel('#fdf8ea').rz(16).ry(4).poe(.1, 1.0, -.15, 2.6); pena('coral', 3.0, .55, 'creme', .2).ry(24).rx(10).poe(-.85, -.75, .15); p = curva([(-.85, -.8, .03), (-1.3, -1.6, .03), (-.6, -2.2, .03), (.2, -1.6, .03), (.9, -2.2, .03), (1.5, -1.5, .03), (2.2, -2.0, .03), (2.9, -1.4, .03), (3.7, -1.9, .03)], 10); tubo(p, .055, '#16324f', 'cetim', 7, chato=.3).poe()
    gente('sentado', 'mostarda', cabelo='coque', maoD=(-.1, -.1, .1)).poe(-.55, -.15, 1.45, .95, rz=-25); q = c.rnd; [barco_papel(cor=k).rz(r).poe(x, y, 0, .5) for k, r, x, y in (('rosinha', 30, 2.8, 4), ('ceu', -20, -3.2, 5), ('amarelo', 60, 3.6, 9))]; nuvens3d(c, [(-6, 18, 6, 6), (5, 20, 7, 5)]); bando(5, c.rnd, ((-5, 5), (12, 16), (5, 8)), cor='branco').poe()

@cena(62)  # lua + mão: a mão que apaga a luz do dia
def _(c):
    c.camera((0, -10, 1.6), (0, 0, 3.6), 54); clima(c, 'ardosia', forca=.62, luz=.7); gramado(c, '#4f6f62', '#3a5650', relevo(2.4, plano=3.5), n=5000); m = mao('relaxada', 'pele2', 'cobalto'); m.rx(180).rz(180).poe(1.1, 3.6, 10.4, 2.3); lua_crescente(1.0, rosto=True).poe(.2, 2.8, 4.2); corda_((.35, 2.8, 5.15), (.75, 3.0, 7.0), .025, 'creme').poe(); halo(c, .2, 3.4, 4.2, 3.0, '#ffe6a8', .55); c.ponto(.2, 1.6, 4.0, 'chama', 180, .5)
    nuvens3d(c, [(2.2, 4.2, 9.6, 6), (-1.8, 5, 10, 5)], '#dfe6ee'); casa('creme', 'petroleo').rz(16).poe(-1.6, 2.2, .1, 1.); gente('sentado_chao', 'coral').poe(.55, -1.0, chaoz(c, .55, -1), 1., rz=160); cachorro('parado').poe(1.35, -1.0, chaoz(c, 1.3, -1), .95, rz=170); bosque(c, 14, (-18, 18, 9, 26), '#3f5f52')

@cena(63)  # ovo + máscara: o ninho dos disfarces
def _(c):
    c.camera((0, -8.6, 2.6), (0, 0, 1.5), 50); clima(c, 'mar-turquesa', chave=(-112, 40)); gramado(c, '#5faa88', '#418a72', relevo(1.6, plano=5), n=7000, flores=90); q = RS(3)
    replica(tubo(curva([(-.7, 0, 0), (0, .12, .05), (.7, 0, 0)], 4), .035, 'nogueira', 'madeira', 5), [(math.cos(a) * r, .9 + math.sin(a) * r * .8, z, q.uniform(.7, 1.2), math.degrees(a) + 90 + q.uniform(-22, 22), q.uniform(-10, 10), q.uniform(-14, 14)) for a, r, z in zip(q.uniform(0, 6.28, 420), 1.75 + q.normal(0, .22, 420), q.uniform(0, .75, 420))], .25, q).poe()
    for i, (x, y, r, k, tp, mk, pn) in enumerate(((-.95, .9, .95, 'creme', 'feliz', 'marfim', 'carmim'), (.35, 1.4, 1.15, '#bfe0e8', 'triste', 'petroleo', None), (1.15, .3, .82, '#f3c9b0', 'feliz', 'mostarda', None), (.0, .0, .72, '#e8d8f0', 'triste', 'marfim', 'violeta'))): ovo(r, k).ry((x) * -7).poe(x, y, .12); mascara(tp, mk, r=r * .54, penas=pn).rz(-x * 8).ry(x * -7).poe(x - x * .05, y - r * .80, .12 + r * .98)
    gente('lanterna', 'laranja', chapeu='orelhas', cchap='laranja', item='lanterna').poe(-1.75, -1.7, 0, rz=150); c.ponto(-1.4, -1.5, .7, 'fogo', 12, .1); bosque(c, 12, (-20, 20, 10, 26), '#3f8a68'); pontos(c, 14, ((-2, 2), (-1, 2), (.5, 4)), (.05, .09), 'branco', 'folha', 'petala')

@cena(64)  # vela + estrela: xadrez de velas
def _(c):
    c.camera((-2.6, -8.6, 4.4), (0, .6, 1.5), 50); clima(c, 'noite-ciano', luz=.6, est=.9); xadrez(c, '#cfe8e6', '#174a5c'); q = RS(6)
    for i, (x, y, h, r) in enumerate(((.5, 1.5, 3.0, .40), (-1.5, 2.5, 2.2, .34), (2.5, 3.5, 2.5, .36), (-.5, 4.5, 1.9, .32), (1.5, 6.5, 2.8, .4), (-2.5, 5.5, 2.6, .36), (3.5, .5, 1.4, .3), (-2.5, .5, 1.2, .28))): vela(h, r, castical=False, acesa=False, sem=i).poe(x, y, 0); estrela(.27, '#ffe08a', 'luz').poe(x, y - .02, h + .36); c.ponto(x, y - .35, h + .3, 'fogo', 34, .2); halo(c, x, y - .1, h + .36, .95, '#ffd890', .45)
    gente('parado', 'carmim', capa='carmim', chapeu='coroa', cchap='ouro').poe(.5, -1.5, 0, rz=150)

@cena(65)  # pássaro + coruja: a capitã do cisne
def _(c):
    c.camera((.8, -10, 1.8), (0, 0, 2.6), 50); clima(c, 'deserto', sol=(-26, 7), chave=(-66, 24)); mar(c, '#3f8f8a', 'marcalmo'); cisne('#fffaf0').rz(-72).poe(0, 1.2, -.35, 5.0); coruja('#7a5236').rz(16).poe(.3, 1.1, 1.22, 1.5); lanterna(.62).poe(-.5, .55, .92); c.ponto(-.5, .2, 1.3, 'fogo', 30, .1); cartola(.24, '#2a2433', 'carmim').rx(-4).poe(.35, 1.14, 3.08) if False else None
    gente('lanterna', 'petroleo', chapeu='gorro', cchap='carmim', item='lanterna').poe(1.2, .95, 1.12, 1., rz=-10); tubo([(1.85, 1.1, .9), (1.85, 1.1, 3.6)], .035, 'nogueira').poe(); chapa([(0, 0), (.9, -.22), (0, -.46)], .02, 'carmim', 'pano').rx(90).poe(1.87, 1.1, 3.55); espuma(c, 0, 1.2, 2.2, 1.1, 110); nuvens3d(c, [(-6, 20, 5, 6), (6, 22, 8, 6)], '#ffe8c8'); bando(8, c.rnd, ((-5, 6), (14, 20), (5, 9))).poe()

@cena(66)  # porta + sol: só uma porta guarda a manhã
def _(c):
    c.camera((0, -10, 2.0), (0, 0, 2.5), 52); clima(c, 'lilas', forca=.55, luz=.45, cheia=.6, est=.5, ceu=[(0, '#c99ac8'), (.35, '#7a62b8'), (1, '#3a2f7a')]); gramado(c, '#5a5a86', '#454672', relevo(1.8, plano=5), n=5000)
    for i, (x, y, k, a) in enumerate(((-3.0, 4.0, 'petroleo', 0), (-1.7, 2.6, 'vinho', 0), (1.75, 2.4, 'cobalto', 0), (3.1, 4.2, 'mata', 0), (-.9, 6.6, 'mogno', 0), (1.3, 7., 'ameixa', 0), (-4.6, 8, 'vinho', 0), (4.8, 8.5, 'petroleo', 0))): no(c, porta(k, a, luz=None, moldura='creme').rz(-x * 5), x, y)
    porta('mostarda', 105, luz='#ffe08a', moldura='creme', forca='luz').poe(.0, 1.2, 0, 1.15); facho((0, 1.0, 1.1), (-.5, -4.5, -.3), .5, 1.9, '#ffd070', .35).poe(); c.ponto(0, .5, 1.2, 'chama', 160, .3); halo(c, 0, .9, 1.3, 2.6, '#ffc860', .5); [esfera(.07 + .05 * (i % 2), '#fff0b0', 'luz', 8).poe(*p) for i, p in enumerate(((.5, .3, 1.8), (-.3, .2, 2.4), (.7, .5, 2.6)))] if False else None
    gente('lanterna', 'carmim', chapeu='capuz', cchap='carmim', item='lanterna').poe(-.75, -2.0, 0, rz=165); passaro('amarelo', pose='voando').rz(-70).poe(.9, .2, 2.7, .8); passaro('amarelo', pose='planando').rz(-60).poe(1.7, 0, 3.5, .8)

@cena(67)  # concha + ponte: a pérola do céu
def _(c):
    c.camera((0, -9.5, 2.2), (0, 0, 2.6), 50); clima(c, 'noite-azul', chave=(-60, 40)); xadrez(c, '#dfe8f8', '#24367a'); concha(2.0, 'rosinha', 'branco').rx(-14).poe(0, 3.0, .35); concha(2.0, 'rosinha', 'branco').rx(80).poe(0, 2.7, .35); lua_cheia(.85).poe(0, 1.9, 1.35); halo(c, 0, 2.4, 1.4, 2.4, '#fff0d0', .5); c.ponto(0, .5, 1.8, 'luar', 120, .5)
    ponte_arco(2.6, .8, .75, '#8f98c0').rz(90).poe(0, -.65, .0) if False else ponte_arco(3.2, .9, .8, '#aab4dc').rz(64).poe(-.7, -.9, 0); gente('parado', 'coral', vestido=True, cabelo='coque').poe(-1.05, -1.6, .72, .95, rz=165); [esfera(r, '#fdf6ec', 'polido', 26).poe(x, y, r) for x, y, r in ((1.6, .2, .22), (2.1, -.8, .15), (1.1, -1.4, .12), (-2.4, .8, .2))]; estrelas3d(c, 26, ((-7, 7), (10, 16), (4, 13)), (.05, .18))

@cena(68)  # árvore + concha: a árvore que dá balões
def _(c):
    c.camera((0, -10, 1.9), (0, 0, 3.2), 52); clima(c, 'rosa-verde', chave=(-118, 40)); mar(c, '#6fb8a4', 'marcalmo'); ilhota(2.0, .5, '#f0dcb8', '#8fb070', 5).poe(-.3, 2, -.08); a = arvore(4.0, seca=True, tronco='#6a4a3a', sem=11, larga=1.2); a.poe(-.3, 2, .35); q = RS(4); ks = ['coral', 'amarelo', 'turquesa', 'rosa', 'cobalto', 'laranja', 'menta', 'carmim', 'violeta']
    for i in range(3): [balao_festa(ks[(j + i * 3) % 9], .5, .24).poe(-.3 + p[0] * 1.02 + q.normal(0, .12), 2 + p[1] + q.normal(0, .1), .35 + p[2] - .15 + q.uniform(0, .35)) for j, p in enumerate(a.pontas) if j % 3 == i]
    concha(.75, 'salmao', 'creme').rx(-18).rz(-14).poe(.95, .75, .28); concha(.4, 'rosinha', 'creme').rx(-30).rz(20).poe(-1.6, .6, .2); bote('#a8563a').poe(1.45, -1.7, .02, .95, rz=64); gente('segurando', 'petroleo', item='balao', citem='carmim', cabelo='trancas', ccab='cab_ruivo').poe(1.45, -1.7, .14, .95, rz=-20); [balao_festa(k, .55, .2).poe(x, y, z) for k, x, y, z in (('coral', 2.6, 4, 5.6), ('amarelo', -3.0, 3, 6.2), ('turquesa', 1.6, 6, 8.2))]

@cena(69)  # gaiola + livro: quem lê não está preso
def _(c):
    c.camera((0, -9.5, 2.6), (0, 0, 2.9), 50); clima(c, 'azul-claro', chave=(-115, 40)); mar_nuvens(c, -2.6, 70, (-26, 26, -1, 70), '#ffffff', '#c8dcf0'); gaiola(1.55, 3.3, aberta=True).rz(14).poe(0, .6, 1.2); corda_((0, .6, 4.9), (0, .6, 12), .04, 'palha').poe(); poltrona('carmim').rz(-18).poe(.15, .8, 1.32, .95); gente('lendo', 'petroleo', cabelo='chanel', item='livro', citem='mostarda').poe(.10, .42, 1.80, 1.02, rz=-18)
    pilha(5, 2).poe(-.85, .3, 1.32, .8); lanterna(.5).poe(1.0, .1, 1.32); c.ponto(.6, -.3, 2.1, 'fogo', 24, .2); [livro_voando(k, a).rx(-18).ry(r).rz(z).poe(x, y, h, .55) for k, a, r, z, x, y, h in (('carmim', 30, 10, 160, 2.3, 1.2, 4.2), ('mostarda', 16, -14, 200, 2.7, 2.4, 5.6), ('petroleo', 36, 8, 170, -2.4, 2, 5.0))]; nuvens3d(c, [(-4.4, 9, 2.6, 5), (4.8, 12, 1.6, 6)])

@cena(70)  # espiral + avião de papel: o morro em caracol
def _(c):
    c.camera((0, -11, 3.4), (0, 0, 2.5), 52); clima(c, 'cinza-ambar', sol=(20, 8), chave=(-50, 26)); gramado(c, '#8a7f4a', '#6a6440', relevo(2., plano=6), n=6000, alto=.18)
    A, T = np.meshgrid(np.linspace(0, 2 * math.pi, 240), np.linspace(0, 1, 160), indexing='ij'); v = 4.; f = ((1 - T) * v + A / (2 * math.pi)); H_ = 5.2 * ((np.floor(f) + suave(.45, .95, f % 1) - A / (2 * math.pi)) / v); H_ = np.clip(H_, 0, 5.2) * suave(1.0, .93, T); R_ = 3.6 * T ** .92; k = suave(.42, .32, f % 1) * suave(.02, .08, f % 1); grade(.2 + np.cos(A) * R_, 4 + np.sin(A) * R_, H_ - .1, mistv(mistura('#7f8a45', '#5f6a38', .3), '#e6cf9a', k), 'grama').poe()
    gente('sentado', 'coral', cabelo='curto', maoD=(.1, -.1, .3)).poe(.2, 3.6, 4.95, 1.0, rz=-15); [aviao_papel(k).rz(r).ry(-8).rx(-8).poe(x, y, z, e) for k, r, x, y, z, e in (('branco', 60, 1.2, 2.6, 5.7, .42), ('branco', 95, 2.1, 1.2, 5.0, .5), ('amarelo', 130, 2.0, -.6, 3.9, .5), ('branco', -130, .3, -1.6, 3.2, .5), ('branco', -90, -1.6, -1.2, 2.6, .5), ('coral', -60, -2.7, .6, 3.4, .5))]
    [no(c, pinheiro(1.2, '#4a5a38', i), x, y) for i, (x, y) in enumerate(((-3.2, 1.), (3.6, 2.), (4.2, 4.5), (-4.4, 5)))]; bando(7, c.rnd, ((-6, 6), (14, 20), (6, 10))).poe()

@cena(71)  # coruja + ovo: a coruja que é farol
def _(c):
    c.camera((0, -10.5, 1.7), (0, 0, 3.1), 52); clima(c, 'pessego', sol=(-18, 4), chave=(-60, 20), forca=.75, luz=.7); mar(c, '#7f7a94', 'marcalmo'); ovo(1.75, 'creme', '#b87a5a', sem=4).poe(.3, 2, -.7); coruja('#8a5a3a', olho='ambar').poe(.3, 1.95, 2.68, 2.5, rz=0)
    for x, dx in ((.08, -4.5), (.52, 5.2)): facho((x, 1.5, 4.38), (dx, -2.5, 5.0), .10, 1.0, '#ffe2a0', .22).poe(); c.ponto(x, 1.0, 4.4, 'chama', 12, .1)
    halo(c, .3, 1.3, 4.4, 1.3, '#ffd890', .4); espuma(c, .3, 2, 1.25, 1.2, 120); veleiro('#7a3a34', 'creme').rz(12).poe(-2.6, 6, -.1, .6); veleiro('#3a4a6a', 'coral').rz(-20).poe(3.0, 9, -.1, .7); bote('#a8563a').poe(-1.4, -1.8, .02, 1., rz=50); gente('apontando', 'cobalto', chapeu='palha', cchap='palha').poe(-1.4, -1.8, .14, rz=160); escada(2.4, .42).rx(-17).poe(1.1, .35, -.1)

@cena(72)  # espelho + chave: a fechadura no meio do campo
def _(c):
    c.camera((0, -9.5, 1.6), (0, 0, 2.5), 50); clima(c, 'menta', chave=(-118, 40)); gramado(c, '#84b878', '#629a66', relevo(1.4, plano=5), flores=220, fcores=('branco', 'amarelo', 'rosa')); buraco = np.concatenate([[( .62 * math.sin(a), 2.75 - .62 * math.cos(a)) for a in np.linspace(.42, 2 * math.pi - .42, 34)], [(-.62, .55), (.62, .55)]]); ct = np.array([(-1.6, 0), (1.6, 0), (1.6, 3.1)] + [(1.6 * math.cos(a), 3.1 + 1.6 * math.sin(a)) for a in np.linspace(.1, math.pi - .1, 24)] + [(-1.6, 3.1)])
    chapa(ct, .4, 'latao', 'metalv', .05, furos=[buraco]).rx(90).poe(.1, 2.2, -.1); [esfera(.09, 'bronze', 'metal', 14).poe(.1 + x, 1.78, z) for x, z in ((-1.35, .3), (1.35, .3), (-1.35, 3.0), (1.35, 3.0), (0, 4.4))]; caixa(1.9, .05, 3.3, '#141a4a', 'luzf', .001).poe(.1, 2.9, .3); lua_crescente(.42, ac='luzf').poe(.15, 2.7, 2.75); [estrela(r, '#fff0b8', 'luz').poe(x, 2.75, z) for x, z, r in ((-.2, 2.2, .06), (.3, 1.7, .05), (-.1, 1.3, .07), (.35, 1.05, .04), (-.25, .85, .05), (.5, 2.6, .05), (-.32, 3.0, .05))]
    chave_('ouro').rx(-9).ry(34).poe(-1.75, .0, .55, 2.0) if False else chave_('ouro').ry(90).rz(-24).poe(-2.0, -1.4, .22, 2.5); gato('sentado', 'carvao').poe(.75, -.6, 0, 1.15, rz=165); passaro('coral', pose='pousado').poe(-.9, -1.75, .42, .8, rz=40); bosque(c, 12, (-20, 20, 11, 26), '#5f9a6a')

@cena(73)  # flor + cogumelo: abrigo de margarida
def _(c):
    c.camera((0, -9, 1.3), (0, 0, 2.5), 50); clima(c, 'ardosia', forca=.8); gramado(c, '#5f8068', '#476a58', relevo(1.4, plano=4), n=9000, alto=.2); f = flor('margarida', 4.2, '#fbfaf2', 'ambar', r=1.9); f.poe(.2, 1.4, -.1)
    [cogumelo(r, h, k, sem=i).poe(x, y, 0) for i, (x, y, r, h, k) in enumerate(((-1.35, .9, .55, .9, 'carmim'), (-1.95, 1.7, .36, .6, 'laranja'), (1.75, 1.3, .46, .75, 'carmim')))]; coelho('sentado', 'creme').poe(-.45, .1, 0, 1.2, rz=20); raposa('sentado').poe(.95, .35, 0, 1.1, rz=-20); coruja().poe(1.72, 1.2, 1.05, .8, rz=-20); rato('sentado').poe(.35, -.35, 0, 1.3, rz=10); gente('guarda', 'amarelo', item='guarda', citem='carmim', chapeu=None).poe(-1.85, -1.5, 0, rz=150)
    chuva(c, 900); [toro(r, .010, '#cfe0ea', 'polido', 30, 4).poe(x, y, .05) for x, y, r in ((1.9, -1.7, .16), (-.8, -2.2, .13), (2.4, -.6, .12))]; bosque(c, 12, (-20, 20, 12, 26), '#48665a')

@cena(74)  # montanha + degraus: a montanha de cabeça para baixo
def _(c):
    c.camera((0, -11, 2.0), (0, 0, 4.0), 54); clima(c, 'mar-turquesa', chave=(-118, 34)); mar(c, '#2a98a8', 'marcalmo'); m = pico(5.2, 3.2, '#6f8f9f', '#ffffff', .55, 4, base='#5f9a5a'); m.rx(180).poe(.2, 5, 9.6); ilha_voadora(3.1, .3, '#6fa85a', sem=4).rx(0).poe(.2, 5, 9.5) if False else None; nuvens3d(c, [(.2, 5, 9.4, 8), (-3.4, 6, 9.7, 5), (3.8, 6, 9.5, 5)], '#fbffff')
    [caixa(1.5 - .03 * i, .5, .14, '#e8f2ee', 'pedra', .02).rz(i * 9).poe(-.9 + math.sin(i * .28) * 1.3, 1.2 + i * .19, .05 + i * .27) for i in range(15)]; gente('sentado', 'coral', cabelo='chanel').poe(-.55, 1.45, 1.05, 1.0, rz=-10); cabra = coelho('parado' if False else 'sentado', 'branco'); cabra.poe(-.1, 2.1, 1.75, .8, rz=-30); espuma(c, -.7, 1.2, 1.1, .6, 80); bando(9, c.rnd, ((-5, 5), (7, 14), (2.5, 6)), cor='branco').poe()

@cena(75)  # mão + pipa: a mão que não larga a pipa
def _(c):
    c.camera((0, -10, 1.6), (0, 0, 3.5), 54); clima(c, 'floresta-noite', chave=(-60, 42)); mar(c, '#1a4a4a', 'marcalmo'); mao('aberta', 'pele4', 'mostarda').rz(12).poe(-.9, 2.2, -.55, 1.75); pipa('ambar', 'coral', 3.4).ry(26).poe(2.1, 4.5, 7.1, 1.7); halo(c, 2.1, 5, 7.1, 3.0, '#ffc070', .4); c.ponto(2.0, 3.6, 7, 'fogo', 90, .5); corda_((-.62, 2.0, 2.3), (2.0, 4.5, 6.5), .022, 'creme', .5).poe()
    tubo([(-.62 + math.cos(a) * .27, 2.15 + math.sin(a) * .3, 2.25 + .012 * a) for a in np.linspace(0, 12.5, 50)], .022, 'creme', 'pano', 5).poe(); espuma(c, -.9, 2.2, 1.0, .6, 90); bote('#8a5a3a').poe(1.4, -1.7, .02, 1., rz=-54); gente('parado', 'coral', chapeu='gorro', cchap='creme').poe(1.4, -1.7, .14, rz=160); lanterna(.5).poe(.75, -1.35, .3); c.ponto(.75, -1.5, .6, 'fogo', 12, .1); [pontos(c, 50, ((-6, 7), (3, 14), (0, .1)), (.02, .05), '#bff0d8', 'luz')]

@cena(76)  # pipa + polvo: o polvo que vira pipa
def _(c):
    c.camera((.6, -10, 1.3), (0, 0, 3.8), 54); clima(c, 'poente-rosa', sol=(-22, 7), chave=(-60, 26)); gramado(c, '#8a7a6a', '#6f5f6a', relevo(2.2, plano=4), n=7000, alto=.2, flores=100, fcores=('rosa', 'creme', 'coral'))
    s = chapa([(0, 1.5), (1.15, .35), (0, -1.5), (-1.15, .35)], .06, 'coral', 'papel', .01).rx(90) + chapa([(0, 1.5), (0, .35), (-1.15, .35)], .02, 'amarelo', 'papel').rx(90).mv(0, -.05, 0) + chapa([(0, -1.5), (1.15, .35), (0, .35)], .02, 'amarelo', 'papel').rx(90).mv(0, -.05, 0) + olho(.26, 'cobalto', None).mv(-.34, -.12, .30) + olho(.26, 'cobalto', None).mv(.34, -.12, .30); q = RS(2)
    for i in range(8): a = (i - 3.5) * .16; t = np.linspace(0, 1, 40); L_ = 3.6 + .5 * math.sin(i * 2); s = s + tubo(np.stack([a * .8 + a * 3.4 * t + .28 * np.sin(t * 8 + i), 0 * t, -1.15 + .10 * abs(i - 3.5) - L_ * t], 1), list(.11 * (1 - t) + .018), ('rosa', 'coral')[i % 2], 'pano', 8) + soma([esfera((.04, .02, .04), 'creme', 'pano', 7).mv(a * .8 + a * 3.4 * u + .28 * math.sin(u * 8 + i), -.09 * (1 - u) - .02, -1.15 + .10 * abs(i - 3.5) - L_ * u) for u in np.linspace(.05, .8, 9)])
    s.ry(-20).poe(-.4, 5, 7.4, 1.1); corda_((1.05, -.5, .72), (-.35, 5, 7.0), .016, 'creme', .9).poe(); gente('segurando', 'petroleo', cabelo='rabo', item='balao', citem='carmim').poe(1.2, -.9, chaoz(c, 1.2, -.9), 1.05, rz=30) if False else gente('puxando', 'petroleo', cabelo='rabo').poe(1.25, -.6, chaoz(c, 1.2, -.6), 1.1, rz=-125); balao_festa('carmim', .7, .15).poe(1.55, -.75, .75)

@cena(77)  # lanterna + balão: o jardim que dá lanternas
def _(c):
    c.camera((0, -9.5, 2.2), (0, 0, 2.2), 52); clima(c, 'amarelo', forca=.62, luz=.45, cheia=.7, ceu=[(0, '#f7cf7a'), (.35, '#d9964a'), (1, '#7a5a5a')], sol=(16, 5), chave=(20, 14)); gramado(c, '#8f8a3a', '#6a6a34', relevo(1.2, plano=6), n=10000, alto=.22); q = RS(4)
    for i, (x, y, h, e) in enumerate(((.9, .6, 2.1, .95), (-1.3, 1.6, 2.7, 1.1), (2.3, 2.6, 2.4, 1.), (-2.7, 3.4, 1.9, .9), (.1, 4.2, 3.0, 1.15), (-1.6, 6.5, 2.5, 1.), (3.7, 6, 2.8, 1.1), (1.7, 8, 2.6, 1.), (-4.4, 8, 2.8, 1.1), (-.3, -.6, 1.0, .55))):
        t = curva([(x, y, 0), (x + .10 * e, y, h * .5), (x + .02, y, h + .15 * e), (x + .24 * e, y, h + .38 * e), (x + .48 * e, y, h + .2 * e)], 7); tubo(t, .045 * e, '#5f7a34', 'folha', 7).poe(); lanterna(.62 * e).poe(x + .48 * e, y, h - .56 * e); c.ponto(x + .48 * e, y - .1, h - .35 * e, 'fogo', 20 * e, .1); halo(c, x + .48 * e, y + .3, h - .3 * e, .8 * e, '#ffb850', .4); [folha(.7 * e, '#5f8a3a', w=.26).ry(-34).rz(a).poe(x + .05, y, h * z) for a, z in ((10 + i * 30, .3), (170 + i * 30, .42))]
    gente('oferecendo', 'petroleo', chapeu='palha', cchap='palha', item='regador', citem='coral').poe(-1.25, -1.5, 0, 1.05, rz=70); balao_ar('coral', 'creme', 1.).poe(2.8, 14, 6.4, 1.); vagalumes(c, 40, ((-4, 4), (-3, 7), (.2, 4.5)), '#ffe08a')

@cena(78)  # baleia + espelho: mergulho no espelho
def _(c):
    c.camera((0, -11, 2.8), (0, 0, 3.3), 52); clima(c, 'vinho-dourado', sol=(-20, 6)); terreno(c, relevo(1.6, plano=6), '#7a3a3f', '#542634'); R_ = 2.5; toro(R_, .19, 'ouro', 'metal', 72, 12).poe(.1, 2.4, .10, (1, .62, 1)); cil(R_, R_, .04, '#c98a7a', 'espelho_', 64).poe(.1, 2.4, .10, (1, .62, 1)); tubo([(-2.3, 1.7, .12), (-4.6, .1, .14)], .17, 'ouro', 'metal', 12).poe()
    b = baleia('#4a6a94', '#f0e2cc').rx(-90).mv(0, 0, 0); b.rx(16).rz(-70).mv(.1, 2.5, 2.2); fatia(b, lambda V: V[:, 2] > .12).poe(); [toro(r, .03, '#ffe0c0', 'polido', 60, 6).poe(.1, 2.4, .15, (1, .62, 1)) for r in (1.35, 1.8)]; q = RS(3)
    pontos(c, 90, ((-2.4, 2.6), (1, 3.6), (.2, 4.2)), (.02, .08), '#ffe8d8', 'vidrof', sem=4); gente('bracos', 'amarelo', cabelo='curto', ccab='cab_preto', pele='pele4').poe(1.75, -1.4, 0, rz=150); bando(8, c.rnd, ((-6, 6), (12, 18), (5, 9))).poe(); c.luz(-150, 32, '#ffd0b0', 1.1, 15)

@cena(79)  # guarda-chuva + ilha: a vila debaixo do guarda-chuva
def _(c):
    c.camera((0, -11, 2.6), (0, 0, 3.2), 52); clima(c, 'roxo-noite', chave=(-55, 44)); gramado(c, '#5a4a8a', '#43377a', relevo(2., plano=5), n=4000); guarda_chuva('carmim', 3.5, '#c04a5a', 1., .92).poe(.2, 4, 0); vila(c, 12, (-2.7, 3.0, 1.6, 6), 5, (.62, .85), fora=[(.2, 4, .5)], altas=.3); c.ponto(.2, 1.6, 3.6, 'fogo', 120, .4); q = RS(6)
    [estrela(r, '#ffe6a0', 'luz').ry(q.uniform(-40, 40)).poe(x, y, z) and tubo([(x + .1, y, z + .15), (x + .75 * l, y + .2, z + 1.7 * l)], [.05 * l, .004], '#fff0c0', 'veu', 6).poe() for x, y, z, r, l in ((-3.2, 5, 6.8, .2, 1.1), (3.6, 6, 8.4, .24, 1.2), (.9, 8, 10.4, .2, 1.1), (-1.5, 6, 9.0, .18, 1.), (4.4, 4, 4.6, .16, .9), (-4.4, 5, 3.4, .16, .9), (2.4, 3, 7.0, .15, .8))]
    gente('guarda', 'amarelo', item='guarda', citem='carmim').poe(-1.6, -1.9, 0, 1.05, rz=160); [no(c, estrela(.13, '#ffe6a0', 'luz'), x, y, dz=.1, rx=-60, rz=r) for x, y, r in ((1.2, -1.8, 20), (2.4, -.6, 70), (-3.2, -.2, 40), (.3, -3.4, 10))]

@cena(80)  # chave + cervo: o bosque das chaves
def _(c):
    c.camera((0, -10, 1.4), (0, 0, 2.9), 52); clima(c, 'azul-claro', chave=(-118, 36)); gramado(c, '#9ab868', '#74984e', relevo(1.4, plano=6), n=9000, flores=180); q = RS(9)
    for i, (x, y, h, k) in enumerate(((-1.7, 1.8, 4.6, 'ouro'), (1.9, 2.6, 5.2, 'cobre'), (-3.6, 4.6, 4.4, 'bronze'), (.4, 6, 5.6, 'latao'), (3.9, 5.5, 4.8, 'ouro'), (-1.8, 9, 5, 'prata'), (2.6, 10, 5.4, 'latao'), (-5.4, 9, 5, 'cobre'), (5.8, 11, 5, 'bronze'))): m = chave_(k, 'metal'); m.rz(q.uniform(-50, 50)).rx(q.uniform(-4, 4)).ry(q.uniform(-6, 6)); no(c, m, x, y, h, dz=-.25)
    cervo('parado').poe(.35, .8, 0, 1.35, rz=65); cervo('andando', galhada=False).poe(-.65, 2.9, 0, 1.15, rz=-60); gente('bracos', 'coral', cabelo='coques').poe(-1.25, -1.6, 0, rz=155); [passaro(k, pose='pousado').poe(x, y, z, .7, rz=r) for k, x, y, z, r in (('azul', -1.7, 1.75, 4.28, 40),)]; [borboleta('amarelo', ab=40).rz(30).rx(-30).poe(1.6, -.8, 1.6, .4)]

@cena(81)  # trem + árvore: o trem que solta folhas em vez de fumaça
def _(c):
    c.camera((-2.8, -10, 1.7), (.2, 0, 2.7), 52); clima(c, 'cinza-ambar', sol=(26, 7)); mar(c, '#6a6a70', 'marespelho'); locomotiva('mata', 'carvao').rz(14).poe(-.9, .3, -.05, 1.6); vagao('vinho').rz(19).poe(2.7, 1.45, -.05, 1.5); vagao('petroleo').rz(24).poe(5.9, 2.95, -.05, 1.5)
    p = RS(3); cx, cy, cz = -2.45, .0, 2.25; tubo(curva([(cx, cy, cz - .1), (cx + .1, cy, cz + .7), (cx + .5, cy + .2, cz + 1.4), (cx + 1.3, cy + .5, cz + 2.)], 6), list(np.linspace(.17, .08, 19)), '#5a3d2a', 'casca', 9).poe(); C_ = [(cx + .5 + i * .52 + p.normal(0, .15), cy + .3 + i * .16 + p.normal(0, .25), cz + 1.6 + 1.5 * math.sin(i * .30) + p.normal(0, .28)) for i in range(11)]; folhagem(C_, [.62 + .055 * i for i in range(11)], 9000, '#a8521f', '#f4b83c', .12, p).poe()
    pontos(c, 60, ((-2, 5), (-1, 3), (.2, 5)), (.05, .08), 'laranja', 'folha', 'petala', cores=['laranja', 'ambar', 'tijolo']); ilhota(.9, .28, '#c9b48a', '#8a8a4a', 3).poe(-2.6, -2.6, -.05); gente('acenando', 'petroleo', cachecol='carmim').poe(-2.55, -2.6, .22, 1., rz=140); bando(6, c.rnd, ((-5, 6), (14, 20), (5, 9))).poe()

@cena(82)  # xícara + farol: remar com a colher
def _(c):
    c.camera((0, -9.5, 2.3), (0, 0, 2.2), 50); clima(c, 'pessego', chave=(-112, 34)); mar(c, '#d9937a', 'mar', onda=.16); xicara('creme', 'coral', '#8a4a24', pires=False).rz(24).rx(5).poe(-.1, .4, -.35, 1.75); gente('puxando', 'petroleo', chapeu='palha', cchap='palha', cachecol='amarelo').poe(-.15, .35, .55, 1.15, rz=-30)
    (tubo([(0, 0, .2), (0, 0, 2.9)], .045, 'prata', 'metal', 9) + esfera((.26, .06, .36), 'prata', 'metal', 24).mv(0, 0, -.05)).ry(38).rx(8).poe(-1.95, -.25, -.1); farol(3.4, 'branco', 'petroleo').poe(2.7, 15, .4); rocha(1.5, '#8a6a5a', 2).poe(2.7, 15, -.5); facho((2.7, 15, 4.3), (-6, 9, 5.4), .1, .9, '#fff0c0', .25).poe(); espuma(c, -.1, .4, 1.0, .9, 90)
    [barco_papel(cor=k).rz(r).poe(x, y, .02, .42) for k, r, x, y in (('branco', 20, 1.9, -.8), ('rosinha', -30, 2.6, 3.4))]; bando(6, c.rnd, ((-5, 5), (12, 18), (5, 8)), cor='nogueira').poe(); nuvens3d(c, [(-5, 18, 4, 6), (6, 24, 8, 6)])

@cena(83)  # peixe + planeta: o planeta do peixe
def _(c):
    c.camera((0, -10, 1.5), (0, 0, 3.3), 52); clima(c, 'menta', chave=(-116, 38)); mar(c, '#5fb8a8', 'marespelho'); esfera(1.75, '#e8fbf8', 'vidro', 64).poe(.1, 3, 4.6); fatia(esfera(1.66, '#3fa0b0', 'geleia', 64), lambda V: V[:, 2] < .45).poe(.1, 3, 4.6); cil(1.58, 1.58, .02, '#8fd8d8', 'geleia', 60).poe(.1, 3, 5.02); peixe('laranja', 'creme').rz(-70).poe(.15, 1.34, 4.35, 1.4); alga(1.0, '#3f8a5a', 2).poe(-.6, 3.2, 3.15); alga(.8, '#5a8a3f', 4).poe(.7, 3.1, 3.2); c.ponto(.1, 1.0, 5.2, '#fff6e0', 60, .5)
    A, R_ = np.meshgrid(np.linspace(0, 2 * math.pi, 121), np.linspace(2.15, 2.85, 9), indexing='ij'); k = np.clip(.5 + .5 * np.sin(R_ * 19), 0, 1); grade(np.cos(A) * R_, np.sin(A) * R_, 0 * A, mistv('creme', 'coral', k), 'cetim').rx(-20).ry(-13).poe(.1, 3, 4.6); bote('#a8563a').poe(-.4, -1.4, .02, 1.1, rz=62); gato('sentado', 'carvao', 'branco').poe(-.35, -1.4, .28, 1.35, rz=165); esfera(.24, 'coral', 'cetim', 22).poe(2.8, 5, 7.6); esfera(.16, 'petroleo', 'cetim', 22).poe(-2.8, 4, 2.6); nuvens3d(c, [(-6, 18, 3, 6), (6, 20, 4, 6)])

@cena(84)  # livro + vela: a casa que é um livro
def _(c):
    c.camera((.8, -9, 1.5), (0, 0, 2.1), 50); clima(c, 'ardosia', forca=.55, luz=.6); gramado(c, '#5a7568', '#425a52', relevo(2., plano=4), n=8000, alto=.2)
    for sg in (-1, 1): (caixa(.10, 2.3, 3.3, 'carmim', 'cetim', .02) + caixa(.16, 2.16, 3.12, '#f6ecd4', 'papel', .01).mv(-sg * .12, 0, .06) + soma([caixa(.01, 1.7, .018, '#a89a80', 'papel', .001, 1).mv(-sg * .205, 0, z) for z in np.arange(.4, 3., .2)])).ry(-sg * 33).poe(sg * 1.86 + .1, 1.2, -.05)
    tubo([(.1, .0, 2.76), (.1, 2.4, 2.76)], .09, 'carmim', 'cetim', 10).poe(); vela(.62, .11).poe(.75, .5, .02); c.ponto(.6, .25, .95, 'fogo', 60, .1); halo(c, .75, .2, .75, 1.1, '#ffb050', .5); gente('lendo', 'mostarda', item='livro', citem='petroleo', cabelo='chanel').poe(-.1, .55, .02, 1.15, rz=10); gato('deitado', 'cinza').poe(-.75, .35, .02, 1., rz=-30); mesa_ = pilha(4, 5); mesa_.poe(-.95, 1.2, .02, .8)
    chuva(c, 900); pedras_ = caminho(c, [(.2, -.4), (.6, -2), (-.4, -4.5), (.5, -8)], .7, '#8a8a80'); poste(2.4).poe(-2.5, 1.4, 0, .95); c.ponto(-2.5, 1.2, 2.05, 'fogo', 24, .1); bosque(c, 14, (-20, 20, 10, 26), '#425f58')
