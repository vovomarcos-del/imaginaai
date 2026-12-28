# -*- coding: utf-8 -*-
"""Cartas 0 a 24."""
from gerar import cena
from cenario import *
from bichos import *
from gente import *

@cena(0)   # balão + porta: o balão que carrega uma porta aberta
def _(c):
    c.camera((0, -10.5, 1.5), (0, 0, 3.5), 50); clima(c, 'poente-rosa', sol=(-13, 6)); mar(c, '#6a6fa8', 'marcalmo')
    b = balao_ar('coral', 'creme', 1.7, cesto=False); b.poe(.2, 3, 3.1)
    porta('petroleo', 60, luz='#ffe9b0').poe(-.25, 3, 1.75); [corda_((x, 3, 3.65), (x * .55 + .2, 3, 4.4)).poe() for x in (-.7, .2)]
    escada_corda((.2, 2.95, 1.75), (.35, .4, .5)).poe(); bote().poe(.35, -.2, .02, 1.15, rz=62); gente('acenando', 'mostarda', chapeu='gorro', cchap='carmim').poe(.45, -.2, .2, rz=170)
    c.ponto(.2, 1.6, 2.6, 'fogo', 30); bando(9, c.rnd, ((-5, 5), (14, 20), (6, 10))).poe(); nuvens3d(c, [(-5, 15, 3.4, 5), (6, 19, 5, 6)], '#ffe2d0')

@cena(1)   # garrafa + peixe: o mar guardado na garrafa
def _(c):
    c.camera((0, -9, 1.7), (0, 0, 2.5), 50); clima(c, 'amarelo', chave=(-110, 40)); dunas(c, '#ecc77e', '#d9a45a', 1.4, plano=3); q = c.rnd
    k = 2.6; torno([(0, .03), (.33 * k, .03), (.395 * k, .09 * k), (.395 * k, .84 * k), (0, .84 * k)], '#2f9fb5', 'geleia', 48).poe(.3, 1.2, 0); garrafa(1.8).poe(.3, 1.2, 0, k)
    c.ponto(.3, .9, 1.9, '#fff0c0', 50, .4); peixe('laranja', 'creme').rz(-78).poe(.35, .20, 1.35, 1.45); [peixe('coral', 'creme').rz(100).poe(.3 + x, 1.3, z, .4) for x, z in ((-.5, .8), (.5, 2.2))]
    pontos(c, 16, ((-.3, 1.), (.9, 1.5), (.4, 2.4)), (.03, .07), '#eaffff', 'luzf'); gente('guarda', 'petroleo', chapeu='palha', cchap='palha', item='lupa', rosto=False).poe(-1.25, -.6, 0, rz=140)
    no(c, concha(.35), 1.9, -2, rz=20, rx=-20); no(c, rocha(.4, '#b08a5a', 3), -2.5, 1.8); nuvens3d(c, [(-6, 18, 6.5, 4), (6, 22, 8, 5)])

@cena(2)   # relógio + nuvem: o relógio que se põe no mar
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 2.9), 50); clima(c, 'vinho-dourado', sol=(0, 9), stam=0, halo=1.2); mar(c, '#4a2a4a')
    relogio(4.6, '#ffe3a0', 'ouro', 9, 3, 'aceso', e=.4).poe(0, 26, 3.3); halo(c, 0, 27, 3.6, 10, '#ffb050', .55); nuvens3d(c, [(-4.6, 22, 5.2, 6), (4.2, 20, 2.4, 5), (5.5, 24, 8., 6), (-5.5, 19, 1.6, 4)], '#ffc9a0')
    bote('#8a4a3a').poe(-.5, -1.6, .03, 1.25, rz=52); gente('remando', 'coral', chapeu='palha', cchap='palha').poe(-.5, -1.6, .14, 1.1, rz=215); c.luz(150, 35, '#ffd0a0', .8, 20); bando(8, c.rnd, ((-4, 5), (12, 16), (5, 9))).poe()

@cena(3)   # pena + lua: a pena que escreve com luz de lua
def _(c):
    c.camera((0, -9, 3.0), (0, 1, 2.1), 52); clima(c, 'roxo-noite'); terreno(c, relevo(1., plano=8), '#4a3a7a', '#362a62')
    lua_crescente(1.5).rz(-20).ry(-15).poe(1.9, 9, 5.4); halo(c, 1.9, 9.6, 5.4, 4.2, '#ffe0a0', .5)
    p = curva([(-3.2, 3.2, .03), (-2.2, 4., .03), (-1.8, 2.6, .03), (-.9, 3.8, .03), (-.6, 2.2, .03), (.3, 3.2, .03), (.1, 1.4, .03), (-1.6, .4, .03), (-1., -1.2, .03), (.8, -.6, .03), (1.6, .3, .03), (.9, .9, .03), (.5, .2, .03)], 12)
    tubo(p, .055, '#ffe9b0', 'luz', 7, chato=.4).poe(); pena('creme', 5.2, .95, 'lilas', .24).ry(20).rz(-12).poe(.5, .2, .02); c.ponto(.4, -.1, .5, 'chama', 30, .2)
    pontos(c, 60, ((-3, 3), (-3, 5), (.1, 2.5)), (.012, .035), 'chama', 'luz', 'brilho'); raposa('sentado').poe(-1.35, -2.0, 0, 1., rz=150)

@cena(4)   # degraus + guarda-chuva: a escada que sobe para o céu
def _(c):
    c.camera((-3.2, -9, 1.6), (.2, 1.4, 2.9), 50); clima(c, 'noite-ciano', chave=(-70, 40)); terreno(c, relevo(1.), '#1f5560', '#17404f')
    for i in range(17): caixa(1.5, .36, .13, '#d9e6e4', 'pedra', .015).poe(.02 * i * i * .16, i * .37 - 1, i * .30)
    gente('sentado', 'coral', chapeu=None).poe(.05, .66, 1.63); guarda_chuva('amarelo', .75).poe(.32, .72, 1.95, 1.05, ry=8)
    lua_cheia(1.1).poe(1.9, 13, 9.6); halo(c, 1.9, 13.6, 9.6, 3.4, '#e8ffff', .5); estrelas3d(c, 46, ((-7, 8), (8, 18), (3, 14)), (.05, .2)); gato('sentado', 'branco').poe(-.5, -.95, .13, .8, rz=-20)

@cena(5)   # coroa + olho: o rei que espia de dentro d'água
def _(c):
    c.camera((0, -9.5, 2.0), (0, 0, 2.6), 50); clima(c, 'deserto', chave=(-100, 34)); mar(c, '#3f9a94', 'marespelho')
    olho(2.1, 'turquesa', 'salmao').poe(.1, 4, 1.0); coroa(1.75).poe(.1, 4, 2.65, (1, 1, 1.05), rx=-4); espuma(c, .1, 3.9, 2.2, 2.0, 200)
    bote('#a8563a').poe(-1.2, -1.6, .03, 1.1, rz=-35); gente('parado', 'cobalto', cabelo='longo', rosto=False).poe(-1.2, -1.6, .15, rz=165); [pico(3, 6, '#d99a5a', None, sem=i, ruga=.14).poe(x, 40, -.3) for i, x in enumerate((-12, 10, 1))]

@cena(6)   # barco + pena: a pena que faz de vela nas dunas
def _(c):
    c.camera((-1, -10, 1.8), (.1, 0, 2.6), 50); clima(c, 'lilas', chave=(-115, 30), ceu=[(0, '#ffe2e6'), (.32, '#c08fd4'), (1, '#4f3a98')]); dunas(c, '#d9b8d0', '#b48fc0', 3.2, plano=2.5)
    b = bote('#7a4668', 'creme', 1.7, .62, .5); b.rz(70).rx(-5).poe(0, 0, -.05, 1.25); tubo([(0, .05, .2), (.05, .05, 1.0)], .06, 'nogueira', 'madeira').poe(); pena('branco', 4.6, 1.05, 'coral', .3).ry(-8).poe(.05, .05, .7); gente('sentado', 'amarelo', chapeu='gorro', cchap='petroleo', cachecol='coral', maoD=(-.12, -.10, .22)).poe(1.12, -.36, .52, 1.0, rz=-62); tubo(curva([(.98, -.62, .98), (.62, -.42, 1.05), (.02, .0, 2.2)], 8), .014, 'creme', n=6).poe()
    passaro('coral', pose='pousado').poe(-1.35, -.45, .72, .55, rz=-60); pontos(c, 40, ((-4, 4), (-5, 5), (.6, 5)), (.02, .05), 'creme', 'papel', 'petala'); nuvens3d(c, [(5, 20, 7, 6), (-6, 22, 5, 5)])

@cena(7)   # lua + mão: a mão que devolve a lua
def _(c):
    c.camera((0, -10, 1.8), (0, 0, 3.0), 50); clima(c, 'noite-azul', chave=(-60, 40)); xadrez(c, '#dfe6f5', '#23315f')
    mao('aberta', 'pele3', 'carmim').rx(-8).poe(0, 1.4, -.3, 1.55); lua_cheia(.95, ac='lua_').poe(0, 1.1, 4.15); halo(c, 0, 1.8, 4.15, 2.9, '#ffeec0', .6); c.ponto(0, -.3, 3.2, 'chama', 60, .4)
    [pecas.poe(x, y, 0, e) for pecas, x, y, e in ((rei_xadrez('carvao', 1.7, peca='torre'), -2.3, 3, 1), (rei_xadrez('marfim', 1.5, peca='peao'), 2.3, 1.2, 1), (rei_xadrez('carvao', 1.4, peca='peao'), 1.6, 5, 1))]; gente('apontando', 'creme', vestido=True, cabelo='trancas').poe(-1.5, -1.3, 0, rz=150)

@cena(8)   # ovo + máscara: quem mora no ovo mascarado
def _(c):
    c.camera((0, -9, 1.6), (0, 0, 2.3), 50); clima(c, 'rosa-verde', chave=(-105, 32)); dunas(c, '#a9bf8a', '#86a26a', 1.8, plano=3)
    ovo(1.75, 'creme').poe(.45, 2.2, -.12); mascara('feliz', 'marfim', r=1.05, penas='turquesa').rz(-4).poe(.42, .72, 1.72)
    gente('lanterna', 'vinho', chapeu='capuz', cchap='vinho').poe(-1.35, -1.1, 0, rz=140); c.ponto(-1.05, -.7, .8, 'fogo', 14); [no(c, flor('tulipa', .5, k, r=.13), x, y) for x, y, k in ((-2.2, .8, 'coral'), (2.3, -.6, 'amarelo'), (2.6, .5, 'coral'), (1.7, -1.6, 'rosa'))]

@cena(9)   # vela + estrela: a vela que acende uma estrela
def _(c):
    c.camera((0, -10, 1.3), (0, 0, 3.0), 50); clima(c, 'azul-claro', chave=(-115, 36), ceu=[(0, '#ffd8b4'), (.24, '#a9b8e4'), (.6, '#4f78c4'), (1, '#21408c')], est=.35); dunas(c, '#f0b890', '#d98f78', 2.6, plano=3); c.ponto(-.2, .3, 4.6, '#ffe08a', 150, .4)
    vela(3.4, .62, castical=False, acesa=False).poe(0, 1.5, -.1); estrela(.85, '#ffd95a', 'luzf').rz(8).poe(0, 1.4, 4.45); halo(c, 0, 1.9, 4.45, 2.6, '#fff0a0', .7); tubo([(0, 1.5, 3.2), (0, 1.5, 3.7)], .035, 'carvao').poe()
    [no(c, vela(h, r, castical=False, acesa=False, sem=i), x, y) for i, (x, y, h, r) in enumerate(((-1.7, .6, 1.2, .3), (1.6, .2, .7, .34), (2.3, 2.6, 2., .36), (-2.6, 3.4, 1.7, .4)))]; escada(3.4, .5).rx(-14).poe(-.05, .02, 0); gente('subindo', 'coral').poe(-.05, -.42, .9, rz=180)

@cena(10)  # pássaro + coruja: a coruja que viaja dormindo
def _(c):
    c.camera((0, -9, .4), (0, 0, .5), 50); clima(c, 'cinza-ambar', sol=(-20, 5), chave=(-60, 25)); mar_nuvens(c, -4.2, 60, (-26, 26, -2, 70), '#e8cfae', '#a08a80')
    passaro('azul', 'creme', 'planando', crista=True).rz(38).ry(-8).poe(0, 0, .1, 3.4); coruja().rz(20).poe(.05, .1, .55, 1.25); mala('#a5673a', .5, .34, .2).rz(35).poe(.75, .75, .62); tubo([(0, -.1, .95), (.4, .5, 1.05), (.9, 1.2, 1.35)], [.08, .07, .03], 'carmim', 'pano', 8, liso=5).poe()
    bando(7, c.rnd, ((-5, 5), (14, 22), (1, 5))).poe(); nuvens3d(c, [(-4.5, 9, 1.8, 5), (5, 14, 3.4, 6)], '#f0d8b8'); pontos(c, 14, ((-2, 3), (-2, 3), (-1, 1.5)), (.04, .08), 'azul', 'folha', 'petala')

@cena(11)  # porta + sol: a porta de onde nasce o sol
def _(c):
    c.camera((0, -9.5, 1.5), (0, 0, 2.5), 50); clima(c, 'pessego', chave=(-20, 22), nevoa=(12, 140)); mar(c, '#c9957f', 'marcalmo')
    porta('turquesa', 128, w=2.1, h=3.9, luz=None, moldura='petroleo').poe(0, 1, 0); sol_(1.02, '#ffc43d', 18, False).poe(.05, 2.4, 1.75); halo(c, .05, 1.6, 1.8, 3.6, '#ffc860', .55); c.ponto(.05, .2, 1.9, 'chama', 160, .6)
    bote('#a8563a').poe(1.15, -2.2, .02, 1., rz=60); gente('parado', 'cobalto', cabelo='chanel', chapeu='bone', cchap='carmim').poe(1.15, -2.2, .15, rz=150); bando(8, c.rnd, ((-5, 5), (12, 18), (5, 9)), cor='nogueira').poe(); nuvens3d(c, [(-5, 18, 3, 6), (5.6, 20, 6, 6)], '#fff2e4')

@cena(12)  # concha + ponte: a ponte para dentro da concha
def _(c):
    c.camera((-1.5, -10.5, 2.4), (.2, 0, 1.7), 50); clima(c, 'menta', chave=(-110, 38)); mar_nuvens(c, -4, 60, (-26, 26, -2, 70), '#f6fbf2', '#cfe8dc')
    concha(2.3, 'salmao', 'creme').poe(1.7, 3.4, .5, rz=-8); ilha_voadora(1.25, 1.7, '#7fae6a').poe(1.7, 3.2, .45); c.ponto(1.7, 2.6, 1.4, 'chama', 60, .3); esfera(.34, '#fff6e6', 'luzf', 28).poe(1.7, 2.7, .95); halo(c, 1.7, 2.4, .95, 1.3, '#ffe8c8', .5)
    ilha_voadora(1.35, 2.2, '#7fae6a', sem=4).poe(-1.9, -1.6, .15); arvoreta(1.7, '#4f9a6a', 2).poe(-2.5, -1.3, .3); ponte_corda((-1.25, -1.15, .31), (1.0, 2.2, .62), 26, .36, .62).poe(); gente('andando', 'carmim', mochila='mostarda', cabelo='coque').poe(-.62, -.21, .13, rz=145)
    bando(6, c.rnd, ((-6, 6), (12, 20), (4, 8))).poe()

@cena(13)  # árvore + concha: a árvore que brotou da concha
def _(c):
    c.camera((0, -10, 1.9), (0, 0, 3.0), 50); clima(c, 'ardosia'); mar(c, '#3f5f78', 'mar', onda=.25)
    ilhota(2.5, .55, '#e6d3b0', None).poe(.2, 1.5, -.05); concha(1.5, 'rosinha', 'branco').rx(-28).poe(.2, 1.0, .35); concha(1.5, 'rosinha', 'branco').rx(62).poe(.2, .8, .42)
    outono(4.2, 3, tronco='#4a3a34', n=6400).poe(.2, 1.3, .6); gente('guarda', 'amarelo', chapeu=None, item='guarda', citem='carmim').poe(-1.25, .1, .48, rz=20); pontos(c, 46, ((-3, 3), (-5, 3), (.2, 4.5)), (.04, .07), 'laranja', 'folha', 'petala', cores=['laranja', 'ambar', 'tijolo']); chuva(c, 380)

@cena(14)  # gaiola + livro: a gaiola de onde fogem as histórias
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 3.0), 50); clima(c, 'mar-turquesa'); mar(c, '#2a9aa8', 'mar')
    gaiola(1.35, 3.0, aberta=True).rz(20).poe(-.6, 2.5, .1); livro_voando('carmim', 18).rx(20).rz(150).poe(-.7, 2.4, 1.2, 1.1)
    [livro_voando(k, a).rx(-24).ry(r).rz(z).poe(x, y, h, e * 1.7) for k, a, r, z, x, y, h, e in (('petroleo', 34, 12, 160, .95, 1.6, 2.9, .85), ('mostarda', 14, -16, 200, 1.7, 2.8, 4.3, .85), ('carmim', 38, 10, 165, .2, 3.4, 5.4, .8), ('roxo', 26, -8, 190, 2.1, 6, 6.2, .9), ('laranja', 30, 14, 170, -1.6, 7, 6.8, .9))]
    pontos(c, 26, ((-2, 3), (1, 5), (1.4, 6)), (.03, .06), 'marfim', 'papel', 'papel'); bote('#a8563a', 'creme').poe(1.2, -1.8, .02, 1.1, rz=-50); gente('apontando', 'coral', cabelo='rabo').poe(1.2, -1.8, .15, rz=170); nuvens3d(c, [(-6, 20, 4, 6), (6, 22, 7, 7)])

@cena(15)  # espiral + avião de papel: o aviãozinho no olho do furacão
def _(c):
    c.camera((0, -10, 2.4), (0, 0, 2.6), 50); clima(c, 'floresta-noite', chave=(-70, 40)); mar(c, '#1c4f50', 'marbravo', onda=.7, sem=4)
    t = np.linspace(0, 1, 260); a = t * 9 * 2 * math.pi
    for k in range(3): tubo(np.stack([.2 + np.cos(a + k * 2.1) * (.25 + 2.1 * t ** 1.5) + .4 * np.sin(t * 5), 6 + np.sin(a + k * 2.1) * (.25 + 2.1 * t ** 1.5), .2 + t * 8.4], 1), list(.05 + .13 * t), ['#7fc8b0', '#a8e0c8', '#4f9a8a'][k], 'nuvem', 6).poe()
    espuma(c, .2, 6, .7, .7, 120, z=.15); aviao_papel().rx(-22).ry(-20).rz(118).poe(-.6, .2, 2.4, 1.25); p = curva([(-.7, .3, 2.3), (.9, 1.6, 1.6), (2.2, 4, 2.4), (1.4, 7, 3.6), (-1.6, 6.6, 4.2), (-1.8, 4, 4.8)], 10); [esfera(.028, 'branco', 'luzf', 6).poe(*p[i]) for i in range(2, len(p), 2)]
    raio_((3.4, 24, 12), (2.2, 22, .3), 3, .09).poe(); raio_((-5.4, 26, 12), (-4.6, 24, .3), 6, .07).poe(); chuva(c, 300, inc=20)

@cena(16)  # coruja + ovo: a coruja que choca a lua
def _(c):
    c.camera((0, -9, 2.2), (0, 0, 2.5), 50); clima(c, 'deserto', sol=(20, 8), chave=(-70, 26)); terreno(c, relevo(2.2, sem=3), '#d9a45a', '#b8763f'); arvore(3.2, seca=True, tronco='#5a3a2a', sem=5, grossa=1.5, prof=2).poe(.4, 1.6, 0)
    q = c.rnd; [tubo(curva([(math.cos(a) * r + .3, math.sin(a) * r * .8 + .6, 2.0 + z), (math.cos(a + .5) * r * 1.05 + .3, math.sin(a + .5) * r * .85 + .6, 2.05 + z), (math.cos(a + 1.1) * r + .3, math.sin(a + 1.1) * r * .8 + .6, 2.0 + z)], 4), .035, varia('nogueira', q), 'madeira', 5).poe() for a, r, z in zip(q.uniform(0, 6.28, 90), q.uniform(.75, 1.25, 90), q.uniform(-.25, .28, 90))]
    esfera((.62, .55, .72), '#fff0c0', 'luzf', 36).poe(.05, .35, 2.75); halo(c, .05, -.3, 2.8, 1.7, '#ffe8a0', .5); coruja('#8a5f3c', asas=.15).poe(.85, .8, 2.35, 1.9, rz=-14); gente('segurando', 'turquesa', item='balao', citem='carmim', chapeu='gorro', cchap='mostarda').poe(-1.5, -1.2, 0, rz=150)
    escada(2.4, .5).rx(-16).poe(-.9, -.15, 0)

@cena(17)  # espelho + chave: a chave que só abre do lado de lá
def _(c):
    c.camera((0, -9, 1.8), (0, 0, 2.3), 50); clima(c, 'lilas', chave=(-120, 34)); dunas(c, '#e2c6d6', '#c49ac8', 2.6, plano=3.4)
    espelho(3.5, 'ouro', '#5a4a9a', ac='polido').rz(-8).poe(.35, 1.4, 0); lua_crescente(.42).poe(.75, 1.15, 2.75); estrelas3d(c, 16, ((-.3, 1.0), (1.05, 1.15), (.9, 3.0)), (.03, .07)); chave_('ouro').ry(28).poe(.1, .98, 1.15, 1.1)
    gente('bracos', 'petroleo', vestido=True, cabelo='longo', ccab='cab_ruivo').poe(-1.15, -.9, 0, rz=150); q = c.rnd; [no(c, chave_(k, 'metalv').rx(-80).rz(q.uniform(0, 360)), x, y, e, dz=.05) for k, x, y, e in (('bronze', 1.6, -1.2, .6), ('prata', -2.1, .4, .5), ('latao', 2.2, .6, .7), ('cobre', .5, -2.4, .5))]; nuvens3d(c, [(-5, 18, 6, 6)])

@cena(18)  # flor + cogumelo: jardim gigante no lago da noite
def _(c):
    c.camera((0, -9, 1.2), (0, 0, 2.7), 50); clima(c, 'noite-azul', chave=(-60, 45)); mar(c, '#1f3f7a', 'marespelho')
    ilhota(2.5, .42, '#7a6a5a', '#3f6a4a', praia=.8).poe(.65, 1.7, -.05); flor('lotus', 2.9, 'rosa', r=1.15).poe(1.1, 1.8, .2); c.ponto(1.1, 1.5, 3.8, '#ffb0d0', 60, .3); halo(c, 1.1, 2.2, 3.4, 2.3, '#ff9ac8', .35)
    [cogumelo(r, h, k, sem=i).poe(x, y, z) for i, (r, h, k, x, y, z) in enumerate(((.95, 2.0, 'carmim', -.45, 2.2, .2), (.5, 1.0, 'laranja', .1, .7, .2), (.36, .7, 'carmim', 1.8, 1.0, .16)))]; c.ponto(-.5, 1.6, 1.3, 'fogo', 30, .2); [grade(*(lambda A, R: (x + np.cos(A) * R * r, y + np.sin(A) * R * r, 0 * A + .02))(*np.meshgrid(np.linspace(.25, 6.0, 30), np.linspace(0, 1, 5), indexing='ij')), '#3f8a5a', 'folha').poe() for x, y, r in ((-1.9, -.8, .6), (1.9, -1.6, .5), (-.4, -2.6, .42), (2.6, .4, .5))]
    gente('bracos', 'amarelo', chapeu='flores').poe(-1.9, -.8, .03, rz=160); vagalumes(c, 60, cor='#bfe8ff')

@cena(19)  # montanha + degraus: a montanha com escada até a neve
def _(c):
    c.camera((0, -10, 1.6), (0, 2, 3.4), 50); clima(c, 'rosa-verde'); gramado(c, '#8fae6a', '#6f9458', relevo(.9, plano=4), flores=160, fcores=('branco', 'rosa', 'amarelo'))
    pico(8.4, 5.6, '#a8869a', '#fff6f4', .55, 4, base='#7fa062').poe(.6, 13, -.4)
    [caixa(.9 - .5 * s, .42, .14, '#fff2e2', 'pedra', .02).poe(.6 + math.sin(s * 15) * 1.5 * (1 - s) ** .8, 7.6 + 5.0 * s, .1 + s * 7.6) for s in np.linspace(0, 1, 44)]
    tubo([(.6, 12.7, 7.9), (.6, 12.7, 9.0)], .035, 'nogueira').poe(); chapa([(0, 0), (.75, -.2), (0, -.42)], .02, 'carmim', 'pano').rx(90).poe(.62, 12.7, 8.95)
    gente('apontando', 'coral', mochila='nogueira', chapeu='bone', cchap='petroleo').poe(-.9, -1.2, 0, rz=165); pinhal(c, 18, (-14, 14, 8, 22), '#4f7a5a', fora=[(.6, 11, 4.5)])

@cena(20)  # mão + pipa: sentado na ponta do dedo do mundo
def _(c):
    c.camera((-1.6, -10.5, 1.0), (.4, 0, 3.6), 52); clima(c, 'azul-claro', chave=(-120, 40)); gramado(c, h=relevo(1.6, plano=3.5), flores=120)
    mao('aponta', 'pele2', 'carmim').rz(-10).poe(-.4, 1.5, -.35, 2.0); gente('sentado', 'mostarda', chapeu='bone', cchap='petroleo', maoD=(-.05, -.12, .35)).poe(-1.14, 1.35, 2.86, .95, rz=35)
    pipa('carmim', 'amarelo', 2.6).ry(24).poe(2.6, 5, 8.2, 1.35); corda_((-.97, 1.05, 3.34), (2.66, 4.94, 8.34), .02, 'branco', .35).poe(); bosque(c, 16, (-18, 18, 14, 30), '#5f8f4a')

@cena(21)  # pipa + polvo: o polvo que solta seis pipas
def _(c):
    c.camera((0, -10, 1.2), (0, 0, 3.4), 54); clima(c, 'cinza-ambar', sol=(-30, 8), chave=(-70, 28)); xadrez(c, '#e6d2ae', '#4a3f45')
    pl = polvo('#c4507a', 'rosinha', rnd=RS(4)); pl.poe(0, .8, .1, 1.7); pt = sorted([p * 1.7 + v3(0, .8, .1) for p in pl.pontas], key=lambda p: p[0])
    for i, (x, y, z, k1, k2) in enumerate(((-2.6, 3, 5.6, 'carmim', 'amarelo'), (-.9, 5, 7.4, 'petroleo', 'creme'), (1.4, 4, 6.4, 'laranja', 'turquesa'), (3.0, 5, 7.9, 'roxo', 'ambar'), (2.5, 1.6, 4.2, 'verde', 'creme'), (-2.4, 7, 9.2, 'cobalto', 'coral'))):
        pipa(k1, k2, 1.7, sem=i).ry(-x * 7 + 4).poe(x, y, z, 1.); p = pt[(0, 2, 5, 7, 6, 1)[i]]; corda_((p[0], p[1], p[2] + .03), (x, y - .05, z + .12), .017, 'creme', .3).poe()

@cena(22)  # lanterna + balão: soltar as luzes no mar
def _(c):
    c.camera((1.2, -9.5, 2.0), (-.1, 0, 3.0), 50); clima(c, 'pessego', sol=(-20, 4), chave=(-26, 16), forca=.72, luz=.6); mar(c, '#7a6a8a', 'marcalmo'); pier(5.5, 1.3, .3).poe(1.3, -6.2, 0); gente('bracos', 'petroleo', chapeu='palha', cchap='palha').poe(1.25, -1.4, .35, rz=165)
    def l(x, y, z, e, k): lanterna(1., cor='nogueira').poe(x, y, z, e); balao_ar(k, 'creme', .8, cesto=False).poe(x, y, z + 1.08 * e, e); soma([tubo([(.13 * math.cos(a), .13 * math.sin(a), 1.72), (0, 0, 1.13)], .010, 'nogueira', 'pano', 5) for a in (.4, 1.97, 3.54, 5.11)]).poe(x, y, z, e); c.ponto(x, y - .1, z + .3 * e, 'fogo', 14 * e * e, .1); halo(c, x, y + .4, z + .4 * e, 1.3 * e, '#ffb060', .45)
    for a in ((.75, -.6, 2.0, .75, 'coral'), (-1.5, 1.6, 3.0, 1.15, 'mostarda'), (2.4, 4, 4.4, 1.1, 'turquesa'), (-.4, 7, 6.6, 1.2, 'coral'), (-4.4, 10, 5.4, 1.2, 'rosa'), (4.6, 14, 8.4, 1.3, 'mostarda'), (.9, 18, 9.6, 1.3, 'creme'), (-4.4, 20, 11, 1.4, 'coral')): l(*a)

@cena(23)  # baleia + espelho: a baleia que sai do espelho
def _(c):
    c.camera((2.4, -10.5, 1.9), (0, 0, 2.7), 52); clima(c, 'menta', chave=(-110, 40)); dunas(c, '#e3d6ae', '#c2b088', 2.6, plano=4)
    M = espelho(5.2, 'ouro', '#2f8f9a', ac='cetim'); M.rz(-22).poe(-.6, 2.6, -.05); b = baleia('#3f6a98').rx(-8).mv(0, -.9, -.1); b = fatia(b, lambda V: V[:, 1] < .3); b.rz(-22).poe(-.55, 2.5, 3.0, 1.0)
    q = c.rnd; pontos(c, 70, ((-2.6, 1.8), (-1.2, 2.2), (.1, 5)), (.02, .07), '#bff0f0', 'vidrof', sem=2); gente('abertos', 'coral', cabelo='coque').poe(1.7, -1.7, 0, rz=150); lago(c, -.7, .8, 1.7, .8, .04, '#4fa0a8', margem=None)

@cena(24)  # guarda-chuva + ilha: a ilha no guarda-chuva virado
def _(c):
    c.camera((0, -10, 3.2), (0, 0, 3.5), 50); clima(c, 'ardosia', nuvens=1.); gramado(c, '#5f7f6a', '#48665a', relevo(3., .06, plano=2, sem=2), n=2000); serra(c, 60, 14, '#6a8098'); g = guarda_chuva('carmim', 2.3, 'creme', 1., .75); g.rx(180).ry(5).poe(.25, 1.2, 6.45)
    s = ilha_voadora(1.55, .5, '#7f9f58', sem=3, franja=False); s.poe(.1, 1.2, 3.25); arvore(2.0, sem=8, n=3600).poe(.7, 1.6, 3.4); casa('creme', 'petroleo').rz(18).poe(-.35, 1.6, 3.42, .62); gente('pescando', 'amarelo', item='vara', chapeu='palha', cchap='palha').poe(-.9, .35, 3.42, .6, rz=-30); chuva(c, 700)

@cena(25)  # chave + cervo: a chave que virou ponte
def _(c):
    c.camera((0, -10, 2.3), (0, 0, 2.1), 50); clima(c, 'mar-turquesa', chave=(-115, 44)); mar(c, '#2a9aa8')
    for x, e, s in ((-2.7, 1.5, 1), (2.8, 1.5, 5)): ilhota(e, 1.0, '#ead2a4', '#6f9a4a', s, praia=.75).poe(x, 1.4, -.1)
    chave_('ouro').rz(0).ry(90).mv(-.5, 0, 0).poe(0, 1.2, 1.28, (6.0, 2.2, 3.0)); cervo('andando', luzes=True).poe(.2, 1.2, 1.36, 1.55, rz=80); arvoreta(2.0, '#5f9a4a', 9).poe(3.2, 2.2, .8); arvoreta(1.8, '#5f9a4a', 4).poe(-3.1, 2.2, .8)
    bote('#a8563a').poe(-.7, -1.9, .02, 1.05, rz=55); gente('guarda', 'coral', item='guarda', citem='amarelo').poe(-.7, -1.9, .15, rz=165); bando(5, c.rnd, ((-5, 5), (12, 18), (5, 8)), cor='branco').poe()

@cena(26)  # trem + árvore: a estação no alto da árvore
def _(c):
    c.camera((-.5, -11, 2.4), (.2, 0, 3.6), 52); clima(c, 'floresta-noite', chave=(-60, 40), est=1); mar_nuvens(c, -1.6, 60, (-26, 26, 0, 70), '#6fa898', '#2f6a60')
    tubo(curva([(1.2, 3, -4), (1.0, 3, 0), (.4, 3, 3), (.7, 3, 6), (.4, 3, 9)], 8), [1.35 - .02 * i for i in range(33)], '#3a3230', 'casca', 26).poe(); [tubo(curva(p, 6), list(np.linspace(r, .1, 6 * (len(p) - 1) + 1)), '#3a3230', 'casca', 12).poe() for p, r in (([(.5, 3, 3.6), (-1.6, 2.6, 4.9), (-3.4, 2.4, 6.2)], .5), ([(.6, 3, 5.4), (2.4, 2.8, 6.4), (4, 2.6, 7.6)], .45), ([(.5, 3, 7), (-1, 3, 8.4), (-2.4, 3, 9.6)], .4))]
    a = np.linspace(-.95 * math.pi, .30 * math.pi, 40); R_ = 2.5; pts = np.stack([.55 + np.cos(a) * R_, 2.6 + np.sin(a) * R_ * .92, 1.0 + (a + 3) * .34], 1); trilhos([tuple(p) for p in pts], .5, .22).poe()
    for i, (k, m) in enumerate(((17, locomotiva('carmim')), (10.4, vagao('petroleo')), (4.0, vagao('mostarda')))): p = pts[int(k)]; d = pts[int(k) + 1] - p; m.rz(180 + math.degrees(math.atan2(d[1], d[0]))).poe(p[0], p[1], p[2] + .06, .62)
    folhagem([(-3.4, 2.4, 6.6), (-2.4, 3, 7.4), (4, 2.6, 7.9), (2.8, 3, 7.4), (-2.4, 3, 9.6), (.4, 3, 9.6), (1.6, 3, 9.2), (-.8, 3.4, 8.8)], 1.5, 9000, '#1f4a3a', '#7fb06a', .13, c.rnd).poe(); [lanterna(.5).poe(x, y, z) and tubo([(x, y, z + .56), (x, y + .12, h)], .022, 'creme', 'papel', 6).poe() and c.ponto(x, y - .1, z + .2, 'fogo', 16, .1) for x, y, z, h in ((-2.2, 2.4, 4.3, 5.3), (2.7, 2.6, 5.6, 6.6))]
    gente('sentado', 'coral', cabelo='trancas').poe(-1.75, 2.45, 5.22, .8, rz=20); vagalumes(c, 50, ((-4, 4), (-3, 5), (0, 9)))

@cena(27)  # xícara + farol: tempestade em copo de chá
def _(c):
    c.camera((0, -10, 3.0), (0, 0, 3.0), 50); clima(c, 'poente-rosa', sol=(-24, 6), chave=(-60, 26)); mar(c, '#6a6fa8', 'marcalmo')
    xicara('branco', 'cobalto', '#8a4a24').rz(-14).poe(.1, 1.2, -.12, 2.9); farol(2.7, 'creme', 'coral').poe(.25, 1.6, 1.75); rocha(.62, '#6a5a58', 3).poe(.25, 1.6, 1.5); facho((.25, 1.6, 4.83), (-5.5, .4, 6.0), .08, .8, '#ffe6b0', .22).poe(); halo(c, .25, 1.3, 4.85, 1.2, '#ffe0a0', .6)
    gente('pescando', 'amarelo', item='vara', chapeu='palha', cchap='palha').poe(-1.19, .70, 1.90, .82, rz=-35); barco_papel().rz(30).poe(1.05, .55, 1.86, .28); bando(7, c.rnd, ((-5, 5), (12, 18), (6, 10))).poe()

@cena(28)  # peixe + planeta: o peixe com anéis de Saturno
def _(c):
    c.camera((0, -9.5, 1.4), (0, 0, 3.0), 52); clima(c, 'amarelo', chave=(-115, 36)); terreno(c, relevo(1.2, plano=5), '#d9a648', '#b8822f')
    peixe('laranja', 'creme', listra='carmim').rz(-68).ry(8).poe(.1, 2.4, 4.0, 4.0); A, R_ = np.meshgrid(np.linspace(0, 2 * math.pi, 121), np.linspace(1.75, 2.75, 12), indexing='ij'); k = np.clip(.5 + .5 * np.sin(R_ * 17) + .3 * np.sin(R_ * 41), 0, 1); grade(np.cos(A) * R_, np.sin(A) * R_, 0 * A, mistv('creme', 'coral', k), 'cetim').rx(-24).ry(-14).poe(.1, 2.4, 4.0)
    for x, y, z, r, k1 in ((-2.7, 2.2, 6.4, .3, 'petroleo'), (2.6, 3, 2.3, .22, 'carmim'), (2.4, 3.4, 6.9, .4, 'turquesa')): esfera(r, k1, 'cetim', 28).poe(x, y, z)
    gente('lanterna', 'petroleo', chapeu='pontudo', cchap='petroleo', item='lanterna').poe(-1.2, -1.6, 0, rz=160); no(c, rocha(.45, '#b0803f', 5), 2, -.4)

@cena(29)  # livro + vela: o livro que se levanta à luz da vela
def _(c):
    c.camera((-.1, -9.8, 4.4), (-.1, .3, 1.8), 50); clima(c, 'vinho-dourado', sol=None, chave=(-40, 24), forca=.55, luz=.5, est=.5); assoalho(14, 16, '#6a3f2c', -7).poe()
    livro_voando('carmim', 4, 2.5, 3.6, .22).poe(0, .4, .05); pp = lambda s, h, y, k: chapa(s, .03, k, 'papel').rx(90).poe(0, y, .28)
    tr_ = lambda x, w, h: [(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, h), (x + w * .72, h), (x, h + w * 1.25), (x - w * .72, h), (x - w / 2, h)]
    for x, w, h, y, k in ((-1.2, .5, 1.2, 1.5, '#e8cfa0'), (-.45, .6, 1.9, 1.7, '#f3e3c2'), (.45, .7, 2.5, 1.9, '#e8cfa0'), (1.25, .5, 1.5, 1.5, '#f3e3c2')): pp(tr_(x, w, h), h, y, k); [caixa(.09, .04, .16, 'janela', 'luzf', .002).poe(x + a, y - .045, .28 + z) for a, z in ((-.1, h * .5), (.1, h * .75), (.0, h * .3))]
    pp([(-1.9, 0), (1.9, 0), (1.9, .55), (1.4, .75), (.9, .5), (.3, .8), (-.4, .55), (-1.1, .8), (-1.9, .5)], 0, .95, '#9ab07a'); pp([(-2.1, 0), (2.1, 0), (2.1, .3), (1.2, .42), (.3, .24), (-.8, .4), (-2.1, .26)], 0, .45, '#6f8f5a'); [chapa([(-.22, 0), (.22, 0), (0, .62)], .02, '#3f6a4a', 'papel').rx(90).poe(x, y, .5) for x, y in ((-1.5, .42), (-1.1, .40), (1.4, .42), (1.75, .40))]
    lua_crescente(.3).poe(1.5, 2.2, 3.7); vela(1.25, .2).poe(-2.35, -1.6, 0); c.ponto(-2.35, -1.75, 1.75, 'fogo', 170, .12); halo(c, -2.35, -1.7, 1.6, 1.5, '#ffb050', .5); oculos(.24).rx(-80).rz(20).poe(1.7, -2.0, .08); gato('deitado', 'carvao').poe(2.5, -.4, 0, 1.1, rz=30)

@cena(30)  # farol + trem: o trem que carrega um farol
def _(c):
    c.camera((-3.4, -9.6, 1.5), (.2, 0, 2.4), 52); clima(c, 'roxo-noite', chave=(-70, 34)); terreno(c, relevo(1.6, plano=4.4, centro=(0, 1)), '#4a3a72', '#33285a'); trilhos([(-14, -1.5, .02), (-6, -.6, .02), (0, .4, .02), (6, 2.4, .02), (14, 7, .02)], .7, .3).poe()
    locomotiva('petroleo').rz(9).poe(-1.6, .1, .06, 1.15); vagao('nogueira', L_=1.6, passageiro=False).rz(13).poe(.95, .62, .06, 1.15); farol(3.4, 'creme', 'carmim').poe(1.05, .65, .85); vagao('vinho').rz(17).poe(3.5, 1.35, .06, 1.1)
    facho((1.05, .6, 4.63), (-8, -4, 5.7), .1, 1.4, '#ffeab8', .20).poe(); halo(c, 1.05, .3, 4.66, 1.4, '#ffe0a0', .6); fumaca([(-2.7, 0, 1.75), (-2.3, .2, 2.7), (-.9, .6, 3.7), (1.2, 1.4, 4.6)], .16, .62, '#8a78b0', 18).poe(); gente('lanterna', 'amarelo', item='lanterna').poe(-2.55, -2.8, 0, rz=130); c.ponto(-2.6, -3.0, .6, 'fogo', 8, .1)

@cena(31)  # envelope + torre: a torre que chegou pelo correio
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 3.0), 50); clima(c, 'noite-ciano'); gramado(c, '#2f6f68', '#235650', relevo(2.2, plano=3.4), n=5000); envelope('#f3e3c2', None, 4.4, 2.9, aberto=True).rx(-6).poe(0, 1.6, -.35)
    torre(4.4, .62, 'pedra', 'carmim').poe(.3, 2.7, .7); casa('salmao', 'petroleo').rz(8).poe(-1.15, 2.6, 1.9, .95); casa('mostarda', 'vinho').rz(-10).poe(1.55, 2.6, 1.85, .85); lua_crescente(.75).rz(10).poe(-2.6, 12, 8.6); halo(c, -2.6, 12.4, 8.6, 2.4, '#e8ffff', .45)
    pontos(c, 22, ((-3, 3), (-1, 4), (3, 7)), (.05, .09), 'creme', 'papel', 'papel'); raposa('sentado').poe(-1.7, -1.4, 0, 1., rz=20); c.ponto(.3, -.4, 2.6, 'fogo', 60, .3)

@cena(32)  # cadeira + coroa: o trono vazio
def _(c):
    c.camera((0, -11, .9), (0, 0, 3.4), 52); clima(c, 'cinza-ambar', sol=(6, 14), chave=(-40, 24)); h = lambda X, Y: 1.3 * np.exp(-((X - .2) ** 2 + (Y - 3) ** 2) / 9) + suave(6, 16, Y) * 1.6 * (fbm(X * .08, Y * .08, 1, 3, 3) + .3); gramado(c, '#8a7a4a', '#6a5c3c', h, n=9000, alto=.22)
    cadeira('mogno', 1., 'carmim', 1.35).rz(-16).poe(.3, 3, 1.15, 4.0); coroa(.62).rz(20).poe(.26, 2.85, 3.18, .98); escada(2.6, .5).rx(-15).poe(-.35, .75, .9); gente('apontando', 'petroleo', cabelo='chanel').poe(-1.5, -.9, chaoz(c, -1.5, -.9), rz=165)
    bando(12, c.rnd, ((-6, 6), (10, 18), (5, 10))).poe(); [no(c, arvore(2.2, seca=True, tronco='#3a2f2c', sem=s), x, y) for x, y, s in ((-4.6, 6, 2), (5.2, 8, 3))]

@cena(33)  # sol + lanterna: o sol guardado para depois
def _(c):
    c.camera((0, -9.5, 1.3), (0, 0, 2.8), 52); clima(c, 'pessego', forca=.62, chave=(-60, 20), luz=.45, nuvens=.9, ncor=('#f0a890', '#8a5a78')); terreno(c, relevo(1.4, plano=4), '#b8705a', '#8f4f4c'); lanterna(1., acesa=False, cor='#3a2a30').poe(.2, 2, -.05, 4.9); sol_(.68, '#ffb52e', 16, True, 'luzf').poe(.2, 1.9, 1.75); c.ponto(.2, .8, 1.8, 'fogo', 420, .6); halo(c, .2, 1.4, 1.8, 3.0, '#ffb050', .5)
    gente('bracos', 'cobalto', cabelo='cachos', ccab='cab_preto', pele='pele4').poe(-1.35, -1.0, 0, rz=150); gato('sentado', 'laranja', 'creme').poe(1.55, -1.2, 0, 1., rz=-150); vagalumes(c, 34, ((-4, 4), (-3, 5), (.2, 6)), '#ffd890'); no(c, arvore(3., seca=True, tronco='#5a3034', sem=4), 4.2, 6); no(c, arvore(2.6, seca=True, tronco='#5a3034', sem=6), -4., 8)

@cena(34)  # ilha + tartaruga: a ilha que nada
def _(c):
    c.camera((1.5, -10.5, 2.6), (0, 0, 2.2), 50); clima(c, 'menta', chave=(-118, 42)); mar(c, '#4fae9c', onda=.12); tartaruga('#6f9a5a', '#6a5a3a').rz(-52).poe(0, 1.5, -.55, 4.3); ilha_voadora(1.45, .5, '#7fae5a', sem=2, franja=True).poe(.25, 1.55, 2.15)
    palmeira(2.4, 3).poe(.75, 1.7, 2.35); casa('creme', 'coral').rz(20).poe(-.35, 1.9, 2.3, .72); arvoreta(1.0, '#5f9a4a', 2).poe(.2, 1.0, 2.3); gente('bracos', 'coral', chapeu='palha', cchap='palha').poe(-.55, .75, 2.3, .62, rz=15); fumaca([(-.55, 1.95, 3.65), (-.4, 2, 4.2), (.3, 2, 4.9)], .06, .3, '#ffffff', 10).poe(); espuma(c, 0, 1.5, 2.9, 2.0, 130); bando(6, c.rnd, ((-6, 5), (10, 18), (5, 8)), cor='branco').poe()
