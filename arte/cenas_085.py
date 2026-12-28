# -*- coding: utf-8 -*-
"""Cartas 85 a 109."""
from gerar import cena
from cenario import *
from bichos import *
from gente import *

@cena(85)  # farol + trem: a última estação fica no mar
def _(c):
    c.camera((-1.6, -10, 2.0), (.3, 0, 2.7), 52); clima(c, 'mar-turquesa', chave=(-112, 38)); mar(c, '#2a9fae', 'marespelho'); trilhos([(-5, -5.4, .03), (-2.6, -2.4, .03), (-.4, .3, .03), (1.6, 3.6, .03), (3., 8, .03), (3.4, 14, .03)], .72, .3).poe(); farol(5.2, 'branco', 'coral').poe(3.6, 16, .1, 1.25); rocha(2.0, '#8a8478', 3).poe(3.6, 16.6, -.5); casa('creme', 'coral').poe(1.8, 15.4, .5, 1.1)
    locomotiva('coral', 'carvao').rz(58).poe(.55, 1.7, .08, .92); vagao('petroleo').rz(60).poe(1.75, 3.75, .08, .92); vagao('mostarda').rz(68).poe(2.55, 6.0, .08, .92); fumaca([(.05, 1.0, 1.5), (-.2, 1.1, 2.3), (-1.1, 1.6, 3.3), (-2.7, 2.4, 4.1)], .13, .6, '#ffffff', 16).poe()
    caixa(1.6, 1.3, .14, 'madeira', 'madeira', .02).poe(-1.75, -.7, .1); [tubo([(x, y, -.6), (x, y, .12)], .05, 'nogueira', 'madeira').poe() for x in (-2.4, -1.1) for y in (-1.2, -.2)]; gente('guarda', 'cobalto', item='guarda', citem='amarelo', chapeu=None).poe(-1.6, -.8, .24, rz=-50); mala('#a5673a', .5, .34, .2).rz(20).poe(-2.05, -.65, .24, .9); bando(7, c.rnd, ((-6, 6), (12, 20), (5, 9)), cor='branco').poe()

@cena(86)  # envelope + torre: a torre das cartas que ninguém abriu
def _(c):
    c.camera((0, -10.5, 1.7), (0, 0, 3.6), 54); clima(c, 'floresta-noite', chave=(-55, 40), luz=1.2); xadrez(c, '#cfe0d0', '#1f4038'); q = RS(3); z = 0; x = 0
    for i in range(30): e = 1.95 - i * .035; x += q.uniform(-.10, .10) + .10 * math.sin(i * .35) * .6; envelope(('marfim', 'creme', '#d8e6e0', '#f0d8c8')[q.randint(4)], ('carmim', 'cobalto', 'mata')[q.randint(3)]).rx(-90).mv(0, -.33, 0).esc(1, 1, 5.).rz(q.uniform(-26, 26)).poe(x, 1.8, z + .09, e); z += .205
    raposa('sentado').poe(x, 1.7, z + .02, 1.0, rz=20); janela(.34, .42, 'nogueira').poe(.05, 1.02, 2.2) if False else None; c.ponto(-1.8, -1.6, 2.8, 'fogo', 60, .3); gente('bracos', 'coral', cabelo='cachos', ccab='cab_ruivo').poe(-1.5, -1.0, 0, rz=150)
    for i in range(16): envelope('marfim', 'carmim').rx(q.uniform(-70, 60)).ry(q.uniform(-50, 50)).rz(q.uniform(-80, 80)).poe(q.uniform(-3.2, 3.2), q.uniform(0, 7), q.uniform(2.4, 8.6), q.uniform(.4, .7))
    [envelope('marfim', 'cobalto').rx(-88).rz(r).poe(px, py, .03, .6) for px, py, r in ((1.4, -1.4, 30), (2.2, .4, -20), (.5, -2.6, 70), (-2.8, .6, 10))]; lua_cheia(.7).poe(2.4, 12, 8.2); halo(c, 2.4, 12.4, 8.2, 2.0, '#e8ffe8', .45)

@cena(87)  # cadeira + coroa: o rei das alturas
def _(c):
    c.camera((0, -11, 3.6), (0, 0, 4.4), 54); clima(c, 'poente-rosa', sol=(18, 5), chave=(40, 16)); mar_nuvens(c, 1.1, 60, (-26, 26, -1, 70), '#ffd8c8', '#c090a8', 3)
    for sx in (-1, 1):
        for sy in (-1, 1): tubo([(.2 + sx * .95, 2.4 + sy * .85, -2), (.2 + sx * .85, 2.4 + sy * .78, 5.4)], .13, 'mogno', 'madeira', 12).poe()
    for z in (3.0, 4.2): [tubo([(.2 - .9, 2.4 + sy * .8, z), (.2 + .9, 2.4 + sy * .8, z)], .07, 'mogno', 'madeira', 8).poe() for sy in (-1, 1)]
    caixa(2.1, 1.9, .18, 'mogno', 'madeira', .05).poe(.2, 2.4, 5.4); caixa(1.8, 1.6, .22, 'carmim', 'pano', .10).poe(.2, 2.35, 5.55); [tubo([(.2 + sx * .86, 3.2, 5.5), (.2 + sx * .92, 3.45, 8.4)], .10, 'mogno', 'madeira', 10).poe() for sx in (-1, 1)]; caixa(2.1, .14, .5, 'mogno', 'madeira', .05).poe(.2, 3.45, 8.1); [tubo([(.2 + x, 3.28, 5.6), (.2 + x, 3.42, 8.2)], .045, 'mogno', 'madeira', 8).poe() for x in (-.5, -.17, .17, .5)]
    gato('sentado', 'carvao', 'branco').poe(.2, 2.2, 5.75, 2.1, rz=6); coroa(.20).poe(.19, 2.02, 7.06, 1.15, rx=-6); escada_corda((-1.0, 1.4, 5.4), (-1.5, .8, 1.4), .4).poe(); bando(9, c.rnd, ((-6, 6), (8, 16), (4, 8))).poe(); c.luz(-150, 25, '#ffd0c0', 1.2, 15)

@cena(88)  # sol + lanterna: rebocar o sol
def _(c):
    c.camera((0, -10, 2.2), (0, 0, 2.7), 52); clima(c, 'amarelo', forca=.72, chave=(30, 20), luz=.35, cheia=1.3, ceu=[(0, '#ffe08a'), (.3, '#f0a050'), (1, '#8a5a68')]); mar(c, '#b8864a', 'mar', onda=.10); sol_(1.85, '#ffc43d', 20, True, 'luzf').poe(.5, 9, 3.0); halo(c, .5, 9.6, 3.0, 6.2, '#ffd060', .5)
    for x, y, r, k in ((-2.2, .8, 38, 'coral'), (.1, -1.2, 5, 'petroleo'), (2.3, 1.2, -32, 'vinho')):
        bote({'coral': '#a8563a', 'petroleo': '#3a6a70', 'vinho': '#7a3048'}[k]).poe(x, y, .02, .95, rz=r); gente('remando', k, chapeu='palha', cchap='palha').poe(x, y, .1, .95, rz=r); lanterna(.5).poe(x + .25 * math.sin(r * R2) + .05, y - .9 * math.cos(r * R2) + .05, .3); c.ponto(x, y - 1.0, .7, 'fogo', 12, .1); corda_((x - .9 * math.sin(r * R2) * -1 * .4, y + .9, .45), (.5 + x * .35, 7.4, 1.9), .025, 'palha', .35).poe()
    bando(9, c.rnd, ((-6, 6), (12, 18), (5, 9)), cor='nogueira').poe()

@cena(89)  # ilha + tartaruga: a ilha que respira
def _(c):
    c.camera((0, -11, .55), (0, 0, -.55), 54); clima(c, 'vinho-dourado', sol=(-16, 8), chave=(-60, 26)); corte_mar(c, '#1f7a8a', '#0c2a4a', frente=-2.4, claro='#c08a70'); t = tartaruga('#7a8a5a', '#6a4a3a').rz(-64).rx(-4); t.poe(0, .6, -2.62, 4.4); ilha_voadora(1.35, .6, '#7a8a45', sem=5).poe(.1, .7, .05); casa('creme', 'tijolo').rz(16).poe(.45, 1.0, .25, .85); pinheiro(1.6, '#3f5a3a').poe(-.55, 1.2, .25); pinheiro(1.2, '#3f5a3a', 2).poe(-.95, .9, .2)
    gente('lanterna', 'amarelo', item='lanterna', chapeu='gorro', cchap='carmim').poe(-.25, .0, .28, .72, rz=-30); c.ponto(-.4, -.3, .7, 'fogo', 10, .1); [peixe(k, 'creme').rz(r).poe(x, y, z, e) for k, r, x, y, z, e in (('laranja', -70, 2.2, .6, -3.8, .7), ('coral', -66, 1.5, 1.4, -4.6, .6), ('amarelo', -72, 2.6, 1.8, -4.9, .6), ('laranja', 80, -2.6, 1, -4.4, .6))]; c.ponto(0, -4, -2.5, '#bff0e8', 220, 1.); bando(7, c.rnd, ((-6, 6), (12, 18), (3, 6))).poe()

@cena(90)  # gato + garrafa: o gato que serve as estrelas
def _(c):
    c.camera((0, -9.5, .4), (0, 0, .8), 50); espaco(c, '#4a2f8a', '#160c36', ('#b070d8', '#2f2070'), .6, est=1.2); lua_crescente(2.3, gorda=.6).rz(8).ry(28).poe(-.2, 1.5, .3); halo(c, -.6, 2.4, 0, 4.0, '#ffe0a0', .30); gato('sentado', 'carvao', 'branco').poe(-.95, .75, -.25 + .55, 1.7, rz=-28) if False else gato('sentado', 'laranja', 'creme').poe(-.35, .75, -1.35, 1.75, rz=-40)
    garrafa(1.8, '#a8f0dc', rolha=False, ac='geleia').ry(118).poe(.55, .2, -.05, .8); q = RS(5); n = 90; t = q.rand(n) ** .8; [estrela(r, k, 'luz').rx(q.uniform(-50, 50)).rz(q.uniform(-60, 60)).poe(1.95 + .5 * u + q.normal(0, .10 + .35 * u), .2 + q.normal(0, .15 + .5 * u), -.62 - 4.2 * u ** 1.5 + q.normal(0, .1), 1.) for u, r, k in zip(t, q.uniform(.03, .11, n), np.array(['#ffe08a', '#fff6d0', '#ffd0f0'])[q.randint(3, size=n)])]; [planeta(r, a, b).poe(x, y, z) for r, a, b, x, y, z in ((.4, 'coral', 'creme', 2.4, 5, 3.7), (.26, 'turquesa', 'creme', -2.7, 4, 3.4))]

@cena(91)  # caracol + flor: a casa que anda de noite
def _(c):
    c.camera((.4, -9.5, 1.1), (0, 0, 2.3), 50); clima(c, 'noite-ciano', chave=(-55, 44)); gramado(c, '#2f6a60', '#214f4c', relevo(1.5, plano=4), n=10000, alto=.2); caracol('#d8d0a8', '#3f7f8a', '#e8e0c0').rz(-66).poe(-.1, .8, 0, 3.0); casa('creme', 'coral', 1.2, 1.1, 1., .9).rz(-14).poe(.45, 1.0, 1.75, 1.05); c.ponto(.3, -.5, 2.5, 'fogo', 30, .2); lanterna(.45).poe(-1.95, .15, 1.55) if False else None; fumaca([(.8, 1.1, 3.75), (1.0, 1.2, 4.4), (1.7, 1.4, 5.2)], .07, .34, '#cfe8e8', 11).poe(); q = RS(4)
    for i in range(26): x, y = q.uniform(-4.5, 4.5), q.uniform(-3.2, 7); k = ('#8af0ff', '#ffd0f0', '#fff0a0')[i % 3]; h = q.uniform(.5, 1.1); (tubo([(0, 0, 0), (.03, 0, h)], .012, '#3f8a6a', 'folha', 5) + torno([(0, 0), (.05, .02), (.10, .10), (.085, .17)], k, 'luzf', 12).mv(.03, 0, h - .02)).poe(x, y, chaoz(c, x, y)) if math.hypot(x, y - .8) > 1.9 else None
    lua_cheia(.9).poe(2.6, 14, 8.4); halo(c, 2.6, 14.4, 8.4, 2.8, '#e0ffff', .5); vagalumes(c, 50, ((-4, 4), (-3, 7), (.3, 4)), '#d8fff0')

@cena(92)  # máscara + gato: a sombra que o gato quer ter
def _(c):
    c.camera((-.5, -9, 1.6), (0, 0, 2.5), 52); clima(c, 'deserto', chave=(-150, 22)); terreno(c, relevo(1.6, plano=6), '#dba765', '#b87f48'); parede(6.2, 5.0, '#f0d8a8', rodape=None, ac='pedra').rz(4).poe(.6, 3.2, -.1); caixa(6.4, .35, .22, '#c99a62', 'pedra', .04).rz(4).poe(.6, 3.2, 4.9)
    pt = lambda q, x=0, z=0: chapa(q, .02, 'preto', 'sombra').rx(90).mv(x, 0, z); s = pt(estrela2d(1.18, .92, 15), -.50, 2.52) + pt(circ(.24, 24), -.98, 3.52) + pt(circ(.24, 24), -.02, 3.52) + pt(circ(.62, 30, ry=.58), -1.10, 2.55) + pt(circ(.42, 24, ry=.29), -1.66, 2.40) + pt([(-1.80, 2.2), (-1.35, 2.2), (-1.52, 1.82)]) + pt(curva([(-1.02, .02), (-1.05, 1.0), (-1.0, 1.9), (-.2, 2.3), (.55, 1.65), (1.05, .9), (1.22, .35), (1.10, .02)], 6)) + pt(circ(.40, 24, ry=.15), -1.18, .15) + pt(circ(.62, 24, ry=.17), .62, .16) + tubo([(1.05, 0, .12), (1.7, 0, .10), (2.05, 0, .55), (1.88, 0, 1.15), (2.08, 0, 1.7)], .075, 'preto', 'sombra', 8, liso=6).esc(1, .15, 1) + pt(estrela2d(.30, .20, 9), 2.10, 1.85)
    s.rz(4).poe(1.05, 3.00, .12, 1.12)
    gato('sentado', 'laranja', 'creme').poe(-.75, -.6, 0, 1.6, rz=14); mk = soma([folha(.34, ('tijolo', 'laranja')[i % 2], w=.14, nerv=False).rx(90).ry(-90 + i * 18) for i in range(20)]).mv(0, .03, 0) + mascara('feliz', 'mostarda', 'ouro', 'tijolo', .20); mk.rz(14).poe(-.68, -.98, .77, 1.); gente('abertos', 'petroleo', cabelo='rabo').poe(-2.1, -.5, 0, .95, rz=-150); no(c, cacto(1.6), 3.8, 1.2); [no(c, rocha(r, '#c08a58', i), x, y) for i, (x, y, r) in enumerate(((2.6, -.8, .3), (-3.4, 1.4, .45)))]

@cena(93)  # polvo + água-viva: o carrossel do polvo
def _(c):
    c.camera((0, -10.5, 1.8), (0, 0, 2.9), 52); clima(c, 'lilas', chave=(-115, 34)); terreno(c, relevo(1., plano=7), '#c9a8d0', '#a888c0'); carrossel(7, 1.9, 2.7, 'coral', 'creme', 12).poe(.1, 2.4, 0, 1.08); polvo('#d0486a', 'rosinha', rnd=RS(7)).poe(.1, 2.4, 3.30, 1.7); q = RS(2)
    for i in range(7): a = i / 7 * 6.283 + .3; k = ('rosa', 'ciano', 'amarelo', 'lilas')[i % 4]; x, y = .1 + math.cos(a) * 3.3, 2.4 + math.sin(a) * 2.2; z = 4.4 + .5 * math.sin(i * 1.7); agua_viva(k, 6, .8, rnd=RS(i)).poe(x, y, z, .62); c.ponto(x, y - .3, z, k, 7, .2)
    gente('segurando', 'petroleo', vestido=True, cabelo='trancas', ccab='cab_loiro', item='balao', citem='amarelo').poe(-1.5, -1.6, 0, rz=150); cachorro('sentado' if False else 'parado').poe(-.85, -1.7, 0, .85, rz=165); bandeirolas((-4.5, 4, 3.4), (4.6, 4, 3.4), 15, .6).poe() if False else None

@cena(94)  # tartaruga + gaiola: a tartaruga que passeia com a lua
def _(c):
    c.camera((1.2, -10, 1.9), (0, 0, 2.3), 50); clima(c, 'noite-azul', chave=(-60, 42)); xadrez(c, '#d8e2f8', '#22336e'); tartaruga('#5f8a7a', '#4a4a7a').rz(-58).poe(0, 1.0, 0, 3.2); gaiola(1.05, 2.3, 'latao', aberta=False).poe(.2, 1.05, 1.32); lua_cheia(.62).poe(.2, 1.05, 2.25); halo(c, .2, .9, 2.25, 1.9, '#fff0c8', .55); c.ponto(.2, -.4, 2.5, 'chama', 90, .5)
    estrelas3d(c, 30, ((-7, 7), (9, 16), (3, 13)), (.05, .18)); [coelho('sentado', 'branco').poe(x, y, 0, .9, rz=r) for x, y, r in ((-2.1, -1.7, -40),)]; pinheiro(2.4, '#1f4a5a').poe(-3.4, 5, 0) if False else None; [esfera(r, 'marfim', 'polido', 24).poe(x, y, r) for x, y, r in ((2.0, -1.6, .13), (1.6, -2.4, .09))]

@cena(95)  # balanço + envelope: a carta lida no ar
def _(c):
    c.camera((0, -9, 2.2), (0, 0, 3.1), 50); clima(c, 'rosa-verde', chave=(-118, 40), nevoa=(16, 150), ceu=[(0, '#ffe6d8'), (.35, '#f2a8b4'), (1, '#8a6fa8')]); xadrez(c, '#ffeade', '#4f8a68'); [balao_festa(k, .1, r).poe(x, y, z) and corda_((x, y, z + .1), (sx, .6, 3.55), .016, 'nogueira').poe() for k, r, x, y, z, sx in (('coral', .52, -1.35, .7, 4.7, -.72), ('amarelo', .46, -.62, 1.1, 5.4, -.72), ('turquesa', .44, -1.6, .2, 5.8, -.72), ('rosa', .5, 1.05, .6, 4.9, .82), ('carmim', .46, 1.65, 1.0, 5.6, .82), ('petroleo', .42, .55, .3, 5.9, .82))]
    [corda_((sx, .6, 3.56), (sx, .6, 1.46), .022, 'nogueira').poe() for sx in (-.72, .82)]; caixa(1.8, .5, .09, 'mogno', 'madeira', .02).poe(.05, .6, 1.42); coelho('sentado', '#9a5f38', 'creme').poe(.22, .6, 1.50, 2.3, rz=-52); (caixa(.62, .012, .80, 'marfim', 'papel', .004) + soma([caixa(.46, .02, .035, '#7a6a5a', 'papel', .001).mv(0, 0, .56 - i * .09) for i in range(6)]) + coracao_(.06, 'carmim').mv(.12, -.02, .10)).rx(-14).rz(-30).poe(-.52, .20, 1.62); envelope('marfim', 'carmim', 1., .66, aberto=True).rx(-62).rz(20).poe(.95, -1.6, .06, 1.1)
    q = RS(3); [envelope('marfim', ('carmim', 'cobalto')[i % 2]).rx(q.uniform(-60, 40)).rz(q.uniform(-70, 70)).ry(q.uniform(-30, 30)).poe(x, y, z, .62) for i, (x, y, z) in enumerate(((-2.4, 2, 2.6), (2.5, 3, 3.4), (-2.9, 5, 4.6), (2.1, .4, 1.2), (3.3, 6, 6.8)))]

@cena(96)  # foguete + pássaro: o foguete que aprendeu com os pássaros
def _(c):
    c.camera((-.6, -10.5, 1.3), (0, 0, 4.0), 54); clima(c, 'mar-turquesa', chave=(-112, 42)); gramado(c, '#6fb07a', '#4f8f66', relevo(2., plano=4), n=8000, flores=140); foguete('creme', 'coral', fogo=False).ry(7).poe(.2, 2.4, 2.2, 1.35); q = RS(5); ks = ['coral', 'amarelo', 'azul', 'branco', 'turquesa', 'laranja', 'carmim', 'violeta']
    for i in range(11): a = i / 11 * 6.283; x, y, z = .45 + math.cos(a) * (1.5 + .5 * (i % 2)), 2.4 + math.sin(a) * 1.3, 7.0 + .75 * (i % 3) + q.uniform(-.2, .2); passaro(ks[i % 8], 'creme', ('voando', 'abaixo', 'planando')[i % 3]).rz(q.uniform(60, 120)).rx(14).poe(x, y, z, .95); corda_((x, y, z - .1), (.55 + .3 * math.cos(a), 2.4, 5.3), .010, 'creme').poe()
    gente('parado', 'amarelo', chapeu='astronauta', calca='branco').poe(-1.35, -1.0, chaoz(c, -1.35, -1.), 1.05, rz=155); caixa(1.7, 1.7, .12, 'pedra', 'pedra', .03).poe(.1, 2.4, -.02); escada(2.2, .4).rx(-10).poe(1.45, 1.9, 0) if False else None; bosque(c, 14, (-20, 20, 11, 28), '#4f9a6a'); nuvens3d(c, [(-5, 16, 5, 6), (6, 20, 8, 6)])

@cena(97)  # âncora + raposa: o sono ancorado
def _(c):
    c.camera((0, -9.8, 1.8), (0, 0, 2.9), 52); clima(c, 'floresta-noite', chave=(-60, 42), luz=1.2); xadrez(c, '#cfe2d4', '#1f423a'); ancora('chumbo').rz(28).ry(-14).poe(.55, .7, -.12, 1.25); r = raposa('deitado'); r.rz(-72).ry(-10).poe(-.55, 1.2, 4.35, 2.4); corrente([(.03, .42, 2.28), (.12, .7, 2.9), (-.2, 1.0, 3.5), (-.35, 1.2, 4.5)], .045).poe(); halo(c, -.5, 2, 4.9, 2.4, '#ffd890', .22); c.ponto(-.8, -.6, 5.2, 'chama', 90, .5)
    gente('sentado', 'coral', cabelo='coque').poe(1.35, .35, .55, 1.0, rz=-10); [nuvem(1.0, '#cfe8dc', i).poe(x, y, z, e) for i, (x, y, z, e) in enumerate(((-1.7, 1.6, 4.5, .9), (.7, 1.9, 4.8, .8), (-.5, 2.2, 5.6, .7)))]; estrelas3d(c, 24, ((-6, 6), (8, 13), (3, 12)), (.05, .16)); [nota(1, '#ffe8b0', 'luzf').poe(x, 1, z, e, 0, 0, r) for x, z, e, r in ((.6, 5.6, .4, 12), (1.1, 6.2, .34, -14), (.7, 6.9, .3, 8))] if False else None; vagalumes(c, 30, ((-4, 4), (-2, 6), (.3, 6)))

@cena(98)  # bicicleta + relógio: pedalando contra o tempo
def _(c):
    c.camera((-.4, -10, 1.5), (0, 0, 2.4), 52); clima(c, 'poente-rosa', sol=(-20, 6), chave=(-70, 26)); xadrez(c, '#f8dcd0', '#5a4a80'); e = 2.35; b = P()
    for x, h, m in ((-1.35, 10, 9), (1.45, 4, 38)): relogio(1.12, '#fff2dc', 'ouro', h, m, e=.12).poe(x, 1.2, 1.16)
    ps = lambda *a: [(x, 1.2, z) for x, z in a]; [tubo(ps(*l), r, k, 'polido', 12).poe() for l, r, k in ((((-1.35, 1.16), (-.95, 2.75)), .06, 'carmim'), (((-.98, 2.6), (.85, 2.45)), .06, 'carmim'), (((-1.05, 2.35), (.15, 1.15)), .06, 'carmim'), (((.15, 1.15), (.95, 2.75)), .06, 'carmim'), (((.15, 1.15), (1.45, 1.16)), .05, 'carmim'), (((.88, 2.5), (1.45, 1.16)), .05, 'carmim'))]; tubo([(-.93, 1.2, 2.75), (-.9, 1.2, 3.05), (-1.0, .75, 3.1), (-.75, .55, 3.05)], .05, 'carvao', 'cetim', 9, liso=4).poe(); tubo([(-.9, 1.2, 3.05), (-1.0, 1.65, 3.1), (-.75, 1.85, 3.05)], .05, 'carvao', 'cetim', 9, liso=4).poe(); esfera((.36, .17, .10), 'nogueira', 'cetim', 20).poe(1.02, 1.2, 2.85); cil(.26, .26, .05, 'ouro', 'metalv', 28).rx(90).poe(.15, 1.15, 1.15)
    gente('subindo', 'petroleo', cachecol='amarelo', chapeu='bone', cchap='petroleo').poe(-.35, .55, 1.0, 1.) if False else gente('parado', 'petroleo', cachecol='amarelo', chapeu='bone', cchap='carmim').poe(-1.7, -1.3, 0, rz=155); [esfera(.02, 'creme', 'papel', 6).poe(3 + i * .3, 1.2, .3) for i in range(3)]; nuvens3d(c, [(5, 18, 3.6, 6), (-6, 22, 7, 6)], '#ffd8cc'); bando(8, c.rnd, ((-6, 6), (12, 18), (5, 9))).poe()

@cena(99)  # moinho + estrela: o moinho que mói estrelas
def _(c):
    c.camera((-1.0, -10.5, 1.5), (.2, 0, 3.4), 52); clima(c, 'amarelo', forca=.72, ceu=[(0, '#ffe39a'), (.35, '#eda94e'), (1, '#8f5a6a')], sol=(-26, 7), chave=(-70, 24)); gramado(c, '#b8963a', '#927636', relevo(2.4, plano=4), n=12000, alto=.26); moinho('creme', 'mogno', 2.9, 20).rz(14).poe(.6, 2.6, 0, 1.28); q = RS(6)
    for i in range(34): t = i / 33; a = t * 7; estrela(.07 + .07 * q.rand(), '#ffe89a', 'luz').rx(q.uniform(-40, 40)).rz(q.uniform(-40, 40)).poe(.2 + (1.2 + 2.6 * t) * math.cos(a) * 1.1, 1.0 + .6 * math.sin(a), 4.4 + (1.2 + 2.2 * t) * math.sin(a) * .9)
    saco = lambda k: torno([(0, 0), (.34, .02), (.40, .24), (.32, .5), (.16, .62), (.22, .72)], k, 'pano', 24); [saco('#d9b98a').poe(x, y, 0, e) and [estrela(.10, '#ffe08a', 'luz').rx(-50).rz(a).poe(x + dx, y + dy, .66 * e) for dx, dy, a in ((.0, -.05, 10), (.10, .04, 50), (-.10, .03, -30))] for x, y, e in ((-1.2, .5, 1.1), (-.55, .15, .95), (-1.7, .1, .8))]; carroca = None; ovelha('parado').poe(-2.3, 2.8, chaoz(c, -2.3, 2.8), 1.0, rz=60); bosque(c, 8, (-20, 20, 14, 28), '#8f7f3a')

@cena(100)  # tenda + peixe: o circo dos peixes voadores
def _(c):
    c.camera((0, -11, 1.7), (0, 0, 3.5), 54); clima(c, 'vinho-dourado', sol=(-28, 5), chave=(-70, 22)); terreno(c, relevo(1.4, plano=7), '#8a4a44', '#5f3038'); tenda(1.9, 1.7, 'carmim', 'creme', 1.9).poe(.2, 4.2, 0, 1.35); c.ponto(.2, 1.0, 1.2, 'fogo', 80, .3); bandeirolas((-4.6, 2, 3.6), (.1, 3.6, 4.9), 11, .5, t=.26).poe(); bandeirolas((5.0, 2, 3.6), (.3, 3.6, 4.9), 11, .5, t=.26).poe()
    for i, (a, k, k2, e) in enumerate(((3.5, 'laranja', 'creme', 2.0), (4.75, 'branco', 'coral', 2.2), (5.9, 'ambar', 'creme', 1.9), (.9, 'coral', 'creme', 1.8), (2.3, 'laranja', 'branco', 1.8))): peixe(k, k2).rz(math.degrees(a) + 180).ry(0).poe(.2 + math.cos(a) * 2.9, 4.2 + math.sin(a) * 2.4, 5.4 + .5 * math.sin(i * 2.2), e)
    caminho(c, [(.2, 1.6), (.0, -.6), (.7, -3), (-.4, -6), (0, -10)], .95, '#d9a878'); [poste(1.7).poe(x, y, 0, .75) and c.ponto(x, y - .1, 1.65, 'fogo', 14, .1) for x, y in ((-1.35, -.6), (1.6, -1.6))]; gente('lanterna', 'petroleo', chapeu='cartola', cchap='carvao', item='lanterna').poe(-.35, -2.2, 0, rz=165); c.ponto(-.2, -2.5, .6, 'fogo', 8, .1); vila(c, 7, (-9, 9, 12, 18), 4, (.8, 1.1)) if False else None

@cena(101)  # sino + vela: o sino que guarda uma chama
def _(c):
    c.camera((0, -10, 1.4), (0, 0, 3.0), 52); clima(c, 'roxo-noite', chave=(-55, 44), luz=.8); gramado(c, '#4f4080', '#3a2f68', relevo(1.8, plano=4), n=7000, alto=.2)
    for sg in (-1, 1): tubo(curva([(.1 + sg * 2.6, 2, -.2), (.1 + sg * 2.5, 2, 2.4), (.1 + sg * 2.1, 2, 4.4), (.1 + sg * .9, 2, 5.7), (.1, 2, 6.0)], 8), list(np.linspace(.34, .16, 33)), '#3f2a3a', 'casca', 12).poe()
    sino('latao', 1.35).poe(.1, 2, 3.0, 1.12); tubo([(.1, 2, 4.3), (.1, 2, 6.0)], .05, 'palha', 'pano').poe(); vela(1.15, .22, castical=False).poe(.1, 1.95, 1.95); tubo([(.1 + dx, 1.95, 3.3), (.1 + dx * 1.1, 1.95, 1.96)] if False else [(.1, 2.2, 3.2), (.1, 2.2, 1.95)], .02, 'latao', 'metal').poe(); cil(.42, .42, .06, 'latao', 'metal', 36).poe(.1, 1.95, 1.90); c.ponto(.1, 1.2, 3.0, 'fogo', 160, .2); halo(c, .1, 1.4, 3.1, 2.4, '#ffb858', .55)
    gente('bracos', 'creme', vestido=True, cabelo='longo', ccab='cab_preto', pele='pele3').poe(-1.15, -1.2, 0, 1.05, rz=155); [borboleta(k, '#4a2a5a', 30, '#ffe0a0').rz(r).rx(-35).poe(x, y, z, .45) for k, r, x, y, z in (('ambar', 20, 1.2, .8, 2.5), ('coral', -30, -.95, .9, 3.4), ('ambar', 60, .9, .6, 3.7))]; [no(c, estrela(.10, '#ffe6a0', 'luz') if False else flor('tulipa', .5, 'lilas', r=.12), x, y) for x, y in ((1.7, -.6), (2.2, .2), (1.3, -1.6), (-2.2, -.2))]

@cena(102)  # regador + porta: regar até nascer uma casa
def _(c):
    c.camera((0, -10, 1.6), (0, 0, 3.0), 52); clima(c, 'noite-ciano', chave=(-60, 42)); gramado(c, '#2f6f66', '#1f5450', relevo(1.4, plano=4), n=9000, alto=.18); r = regador_('coral').rz(0); r.ry(34).poe(-1.45, 1.6, 4.6, 2.3); mao('relaxada', 'pele3', 'mostarda').rx(180).poe(-1.9, 2.2, 8.6, 1.4) if False else None; porta('mostarda', 0, luz=None, moldura='creme', arco=True).poe(1.05, 1.4, -.05, 1.0); janela(.5, .6, 'creme').rz(0).poe(.0, 1.8, 1.0) if False else None
    [cipo((1.05 + sx * .55, 1.35, 0), (1.05 + sx * .2, 1.35, 2.35), -.10, '#5a9a4a', .03, 14, s).poe() for sx, s in ((-1, 1), (1, 2))]; [flor(tp, h, k, r=rr).poe(x, y, 0) for tp, h, k, rr, x, y in (('girassol', 1.3, 'amarelo', .28, 2.1, 1.3), ('tulipa', .8, 'coral', .16, .1, 1.0), ('margarida', .7, 'branco', .18, 1.75, .6), ('tulipa', .6, 'rosa', .14, .35, .6), ('papoula', .9, 'carmim', .18, 2.5, .9))]; chuva(c, 230, ((.25, 1.75), (.9, 1.9), (.4, 4.7)), '#c8fbff', .28, -8, r=.011)
    pontos(c, 40, ((.2, 2.), (.6, 2), (.2, 3.8)), (.015, .04), '#e0ffff', 'luz', sem=2); gente('guarda', 'petroleo', item='guarda', citem='amarelo').poe(-.9, -1.4, 0, 1.05, rz=150); lua_crescente(.7).poe(2.6, 12, 8.6); halo(c, 2.6, 12.4, 8.6, 2.2, '#e0ffff', .45); c.ponto(1.0, -.4, 1.6, '#c8f8ff', 40, .4)

@cena(103)  # cacto + flor: a flor que só abre para visitas
def _(c):
    c.camera((-.2, -10, 1.7), (.1, 0, 2.9), 52); clima(c, 'deserto', sol=(-24, 6), chave=(-70, 26), ceu=[(0, '#ffdf9a'), (.3, '#f29a5a'), (1, '#6a4a86')]); mar(c, '#2f7f86', 'mar', onda=.09); ilhota(1.5, .5, '#e8c890', '#b8a050', praia=.8).poe(.75, 2.2, -.08); cacto(3.3, '#3f8a5a', bracos=2, sem=3).poe(.75, 2.3, .3)
    fl = flor('lotus', .04, 'rosa', 'amarelo', r=1.05) + soma([petala(1.0, .42, 'magenta', -.3).ry(-14).rz(i * 40 + 12) for i in range(9)]).mv(0, 0, .02); fl.rx(26).poe(.75, 2.25, 3.62); c.ponto(.6, .9, 4.6, '#ffd0a0', 60, .3); bote('#a8563a').poe(-1.35, -.5, .02, 1.05, rz=62); gente('bracos', 'cobalto', chapeu='palha', cchap='palha').poe(-1.35, -.5, .15, 1.0, rz=140); [borboleta(k, 'nogueira', 32).rx(-40).rz(r).poe(x, y, z, .6) for k, r, x, y, z in (('amarelo', 30, -.75, 1.4, 4.6), ('coral', -40, 2.2, 1.6, 4.9), ('creme', 10, .2, 1.0, 5.3))]
    rocha(.35, '#a87a58', 2).poe(2.05, 1.5, .15); bando(5, c.rnd, ((-6, 6), (14, 18), (5, 8))).poe()

@cena(104)  # vulcão + borboleta: a erupção de borboletas
def _(c):
    c.camera((0, -10, 1.8), (0, 0, 3.6), 54); clima(c, 'lilas', sol=(22, 9), chave=(-60, 30)); mar(c, '#8a7ab8', 'marcalmo'); vulcao(4.6, 5.4, '#6a5a88', ativo=False, sem=4).poe(.4, 9, -.1); q = RS(4); T = [[] for _ in range(6)]
    for i in range(150): t = q.rand() ** .75; a = q.uniform(0, 6.283); R = .35 + 2.7 * t ** 1.2; T[i % 6].append((.4 + 1.3 * t * t + math.cos(a) * R, 8.4 - 3.5 * t + math.sin(a) * R * .8, 4.2 + 6.0 * t, .42 + .55 * t, q.uniform(0, 360), q.uniform(-70, -10), q.uniform(-30, 30)))
    [replica(borboleta(k, k2, 34), t).poe() for (k, k2), t in zip((('coral', 'vinho'), ('amarelo', 'nogueira'), ('rosa', 'ameixa'), ('laranja', 'carvao'), ('branco', 'lilas'), ('turquesa', 'marinho')), T)]
    halo(c, .4, 9.5, 4.6, 3.2, '#ffd8e8', .5); rocha(.95, '#7a6a90', 6, .45).poe(-1.35, -1.1, -.18); gente('bracos', 'mostarda', vestido=True, cabelo='trancas', ccab='cab_preto', pele='pele3').poe(-1.35, -1.2, .30, 1.05, rz=155); [rocha(r, '#7a6a90', s).poe(x, y, -.1) for s, (r, x, y) in enumerate(((.4, 2.2, 1.5), (.6, 3.4, 4.5), (.5, -3.4, 3.5)))]; [borboleta(k, 'nogueira', 40).rz(r).rx(-20).poe(x, y, z, .8) for k, r, x, y, z in (('amarelo', 40, .5, -1.4, 2.1), ('coral', -30, 1.7, -.6, 3.2))]

@cena(105)  # borboleta + garrafa: agora a coleção é da borboleta
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 3.1), 52); clima(c, 'noite-azul', chave=(-58, 40), luz=1.15); gramado(c, '#2f4f7a', '#24395f', relevo(1.6, plano=4), n=8000, alto=.2); garrafa(1.8, '#d8ecff').poe(0, 1.6, 0, 2.05); esfera((.60, .60, .10), '#5f7f4a', 'terra', 30).poe(0, 1.6, .12); capim(c, 160, None, .14, '#5f8a4a', z=.2) if False else None
    gente('abracado', 'coral', cabelo='chanel', ccab='cab_ruivo').poe(.0, 1.45, .2, 1.05, rz=-14); lanterna(.45).poe(.36, 1.15, .2); c.ponto(.1, .55, .9, 'fogo', 34, .12); borboleta('cobalto', '#141432', 24, '#cfe6ff').rx(62).rz(6).poe(0, 1.35, 4.35, 4.6); halo(c, 0, 2.6, 4.6, 3.6, '#8fb8ff', .42); c.ponto(0, -1.6, 5.2, '#cfe0ff', 90, .5)
    [garrafa(1.8, '#d8ecff').poe(x, y, chaoz(c, x, y), e) and c.ponto(x, y, chaoz(c, x, y) + .5 * e, 'fogo', 10 * e, .1) and gente(po, k).poe(x, y, chaoz(c, x, y) + .05, .52 * e, rz=r) for x, y, e, po, k, r in ((-2.5, 5, 1.4, 'sentado_chao', 'amarelo', 30), (2.7, 6, 1.3, 'parado', 'verde', -20))]; vagalumes(c, 34, ((-4, 4), (-3, 7), (.3, 4)), '#fff0a0')

@cena(106)  # cartola + tenda: o circo navega numa cartola
def _(c):
    c.camera((-.5, -10.5, 1.9), (0, 0, 3.0), 53); clima(c, 'rosa-verde', chave=(-118, 40), ceu=[(0, '#ffe8d8'), (.4, '#f4b4bc'), (1, '#7fb0a0')]); mar(c, '#5fae98', 'mar', onda=.12); cartola(1.25, '#1d1b24', 'amarelo', acima=False).ry(5).poe(.15, 2, -.15); tenda(1.25, .75, 'carmim', 'creme', 1.6).ry(5).poe(.32, 2, 1.42, 1.0); bandeirolas((-1.75, 2, 1.87), (.52, 2, 3.97), 6, .1, t=.2).poe(); bandeirolas((2.05, 2, 1.72), (.56, 2, 3.97), 6, .1, t=.2).poe()
    gente('parado', 'carmim', chapeu='cartola', cchap='carvao', calca='branco').poe(-1.15, 1.25, 1.69, .92, rz=40); elefante('#9a93a8').poe(1.55, 1.35, 1.55, .5, rz=-60); [passaro('branco', 'cinza', 'planando', bico='laranja').rz(r).poe(x, y, z, 1.1) for r, x, y, z in ((60, -2.1, 3, 4.6), (100, 2.3, 4, 5.4), (80, 1.2, 6, 6.6))]; [balao_festa(k, .5, .2).poe(-1.05, 1.1, 2.1 + .1 * i, 1.) if False else None for i, k in enumerate(())]
    [peixe('laranja', 'creme').rz(-80).ry(r).poe(x, .2, z, 1.2) for r, x, z in ((-35, -2.3, .55), (30, 2.35, .4))]; espuma(c, .15, 1.9, 1.35, 1.0, 240); nuvens3d(c, [(-5, 18, 3.6, 6), (6, 22, 6.5, 6)], '#fff0ea')

@cena(107)  # piano + caracol: o píer de teclas
def _(c):
    c.camera((-1.7, -9.5, 2.5), (.1, 0, 1.9), 52); clima(c, 'azul-claro', chave=(-118, 44)); mar(c, '#4a9fd0', 'mar', onda=.10); f = lambda y: .9 * math.sin((y + 1) * .19) + .02 * y * (y > 8); n = 0
    for i in range(-14, 74): y = i * .52; caixa(2.5, .50, .22, 'marfim', 'polido', .03).poe(f(y), y, .24); (i % 7) in (0, 1, 3, 4, 5) and caixa(1.45, .27, .20, 'carvao', 'polido', .03).poe(f(y) + .53, y + .26, .42)
    caracol('#e8d2a0', 'coral', 'creme').rz(-112).poe(f(2.2) - .2, 2.2, .35, 2.6); gente('andando', 'amarelo', item='balao', citem='carmim', cabelo='curto').poe(f(-1.6) - .55, -1.6, .35, .95, rz=172); q = RS(3)
    for i, (x, y, z, t, k) in enumerate(((-.8, 2.6, 2.6, 1, 'marinho'), (.1, 3.2, 3.3, 2, 'carmim'), (1.1, 4.0, 3.9, 3, 'marinho'), (.4, 5, 4.9, 1, 'marinho'), (1.9, 6, 5.4, 2, 'ouro'), (-.9, 6, 5.7, 3, 'marinho'), (1.2, 7, 6.8, 1, 'carmim'))): nota(t, k).ry(q.uniform(-18, 18)).poe(x, y, z, .9)
    bando(6, c.rnd, ((-6, 6), (12, 18), (5, 9)), cor='branco').poe(); nuvens3d(c, [(-6, 20, 4, 6), (7, 26, 5, 7)])

@cena(108)  # foguete + envelope: carta expressa
def _(c):
    c.camera((0, -10.5, 1.5), (0, 0, 3.5), 54); clima(c, 'cinza-ambar', sol=(-20, 5), chave=(-65, 28), ceu=[(0, '#f8d49a'), (.3, '#c89a82'), (1, '#3f3f5a')], est=.6); gramado(c, '#8a7a5a', '#6a5f50', relevo(1.6, plano=5), n=8000, alto=.2); envelope('#f2e6cc', None, 1., .66, aberto=True).poe(.1, 2.3, -.05, 3.7); foguete('creme', 'carmim').ry(6).poe(.25, 2.75, 4.0, 1.25); c.ponto(.1, 1.6, 3.1, 'fogo', 160, .3); halo(c, .1, 3.2, 3.0, 2.2, '#ffb060', .5)
    [fumaca(p, .16, .62, '#f6dcc0', 14, s).poe() for s, p in enumerate(([(0, 2.6, 2.6), (-.7, 2.5, 2.7), (-1.7, 2.3, 2.5), (-2.6, 2.0, 2.0)], [(.2, 2.6, 2.6), (.9, 2.5, 2.7), (1.9, 2.3, 2.5), (2.9, 2.0, 2.1)]))]; gente('lanterna', 'cobalto', item='lanterna', chapeu='gorro', cchap='mostarda', cachecol='carmim').poe(-1.5, -1.4, 0, rz=155); c.ponto(-1.3, -1.7, .7, 'fogo', 10, .1); q = RS(2); [envelope('marfim', 'carmim').rx(-88).rz(r).poe(x, y, .06, .5) for r, x, y in ((20, 1.2, -1.2), (-40, 1.9, -.6), (70, .5, -.5))]; caixa(.5, .02, .5, 'carmim', 'papel', .01).poe(1.55, 2.22, 1.85) if False else None

@cena(109)  # âncora + xícara: chá em porto seguro
def _(c):
    c.camera((0, -11, .9), (0, 0, -.35), 54); clima(c, 'pessego', sol=(-24, 9), chave=(-70, 34)); corte_mar(c, '#2fa39c', '#1a5f74', frente=-2.4, claro='#b8f0dc'); xicara('coral', 'branco', '#8a4a22', pires=False, r=.5).poe(.1, .5, -.95, 2.9); corrente([(1.4, .3, -.3), (1.35, .0, -1.2), (.8, -.4, -1.9), (.75, -.6, -2.6)], .06, 'ouro').poe(); ancora('carmim').rz(20).ry(10).poe(.55, -.6, -4.45, .95); q = RS(1)
    fumaca([(0, .6, 1.2), (-.2, .8, 2.2), (.3, 1, 3.3), (-.1, 1.4, 4.4)], .12, .5, '#fff4ea', 14).poe(); gato('deitado', 'laranja', 'creme').poe(.1, .1, 1.42, 1.3, rz=70) if False else None; passaro('branco', 'cinza', 'pousado', bico='laranja').rz(40).poe(-1.2, .3, 1.06, 1.3); [peixe(k, 'creme').rz(r).poe(x, y, z, e) for k, r, x, y, z, e in (('coral', -75, -1.6, .2, -2.4, 1.0), ('amarelo', -70, -2.2, .8, -3.2, .8), ('laranja', 80, 2.4, .4, -3.0, .8), ('coral', -78, -.9, 1, -3.7, .7))]
    esfera((9, 4, .8), '#e8d8a8', 'terra', 40).poe(0, 1.4, -5.75); [no(c, alga(1.5, '#3f8a5a', i), x, y) if False else alga(1.5, '#3f8a5a', i).poe(x, y, -5.0, e) for i, (x, y, e) in enumerate(((-2.4, 1, 1.1), (2.9, 1.2, 1.3), (-1.7, 1.8, .8), (3.4, .6, .9)))]; [coral_(.9, k, i).poe(x, y, -4.95, .8) for i, (k, x, y) in enumerate((('coral', -.6, .9), ('rosa', 2.2, .6)))]; c.ponto(0, -5, -2.8, '#e8fff4', 420, 1.)

@cena(110)  # bicicleta + cervo: o reflexo conta outra história
def _(c):
    c.camera((0, -9.5, 2.3), (0, 0, 1.55), 54); clima(c, 'menta', chave=(-62, 38)); mar(c, '#5fae98', 'marespelho'); caixa(7.5, 1.3, .16, '#9aa890', 'pedra', .05).poe(0, 2.1, .04); NO_ESPELHO[0] = False; bicicleta('carmim').poe(.55, 2.0, .12, 2.5); NO_ESPELHO[0] = True; reflexo(c, cervo('parado', '#c0622a', 'creme', True).rz(-90), .55, 2.0, .10, 2.15, cor='#5fae98', t=.06)
    gente('guarda', 'mostarda', item='guarda', citem='coral', cabelo='longo', ccab='cab_loiro').poe(-1.9, 1.85, .12, 1.05, rz=-150); pinhal(c, 40, (-22, 22, 16, 30), '#4f8a78', 3.4); nuvens3d(c, [(-6, 22, 5.5, 6), (6, 26, 7.5, 7)], '#f0fff8'); [junco(12, 1.0, '#4f8a5a', i).poe(x, y, 0) for i, (x, y) in enumerate(((3.1, 1.2), (-3.4, 1.5), (3.6, 2.9)))]

@cena(111)  # moinho + barco: o vento leva o moinho
def _(c):
    c.camera((-1.2, -10.5, 1.8), (.1, 0, 2.9), 53); clima(c, 'ardosia', chave=(-62, 34)); h = lambda X, Y: .30 * np.sin(X * .8 + Y * .35) + .22 * np.sin(Y * .7 - X * .3 + 1); xadrez(c, '#e6ebee', '#2f4458', h=h, k=4); b = bote('#7a4a34', 'creme', 2.5, 1.0, .85) + moinho('creme', 'carmim', 2.4, 28).esc(.86).mv(0, .25, .35); b.rz(-62).rx(0).ry(-5).poe(.45, 2.6, chaoz(c, .45, 2.6) - .05, 1.05)
    gente('apontando', 'amarelo', chapeu='capuz', cchap='amarelo', capa='amarelo').poe(-1.75, 1.55, chaoz(c, -1.4, 1.6) + 1.0, .95, rz=-60); q = RS(4); [rei_xadrez('marfim' if i % 2 else 'carvao', 1.6, peca=p).ry(q.uniform(-14, 14)).poe(x, y, chaoz(c, x, y) - .05, e) for i, (p, x, y, e) in enumerate((('torre', -2.9, 6, 1.1), ('peao', 2.8, -.2, .8), ('peao', -2.2, -2.2, .7), ('rei', 4.6, 9, 1.5), ('peao', 3.4, 4.2, .9)))]
    bando(8, c.rnd, ((-6, 6), (12, 18), (5, 9)), cor='branco').poe(); nuvens3d(c, [(-6, 18, 5, 7), (6, 22, 3.5, 7), (1, 26, 8.5, 7)], '#dfe6ec')

@cena(112)  # tenda + mão: espiar o circo por baixo
def _(c):
    c.camera((0, -11, 1.5), (0, 0, 3.6), 54); clima(c, 'roxo-noite', chave=(-55, 44), luz=.9); dunas(c, '#6a549a', '#4a3a7a'); tenda(1.6, 1.0, 'carmim', 'creme', 1.7).ry(8).poe(.1, 3, 2.35, 1.25); mao('relaxada', 'pele3', 'mostarda').rx(180).rz(12).poe(.62, 2.6, 8.25, 1.5); cil(2.0, 2.0, .12, 'carmim', 'fosco', 60).poe(.2, 3, -.02); cil(1.85, 1.85, .15, '#e8c07a', 'terra', 60).poe(.2, 3, -.02); c.ponto(.2, 2.4, 2.4, 'fogo', 190, .4)
    esfera(.42, 'cobalto', 'polido', 30).poe(.35, 3.2, .55); elefante('#9a93a8').poe(.35, 3.2, .93, .62, rz=-50); gente('dancando', 'rosa', vestido=True, cabelo='coque').poe(-.75, 2.4, .13, .72); gente('bracos', 'carmim', chapeu='cartola', cchap='carvao').poe(1.35, 2.3, .13, .72, rz=-15); cachorro('sentado', 'branco', 'creme').poe(-.2, 1.7, .13, .7); [estrela(.12, '#ffe08a', 'luz').poe(x, 2.2, z) for x, z in ((-1.2, 1.6), (1.6, 1.7), (.9, 2.1), (-.5, 2.0))]; [vagao('petroleo').rz(30).poe(-3.6, 6, chaoz(c, -3.6, 6), .9) if False else None]
