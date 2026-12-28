# -*- coding: utf-8 -*-
"""Cartas 35 a 59."""
from gerar import cena
from cenario import *
from bichos import *
from gente import *

@cena(35)  # gato + garrafa: o gato engarrafado, entrega pelo céu
def _(c):
    c.camera((0, -9, -.2), (0, 0, .7), 50); clima(c, 'ardosia', chave=(-110, 40)); mar_nuvens(c, -3.6, 60, (-26, 26, -1, 70), '#dfe6ec', '#8ea2b4'); garrafa(1.8, '#d8f2e6').ry(78).poe(-1.9, 0, -.6, 2.1)
    gato('sentado', 'laranja', 'creme', olho_cor='verde').poe(-.35, -.05, -.78, 1.55, rz=14); q = c.rnd
    for x, z, k, r in ((-1.9, 2.6, 'azul', 20), (-.4, 3.4, 'coral', -8), (1.3, 2.7, 'mostarda', -24)): passaro(k, 'creme', 'voando').rz(r + 90).poe(x, .1, z, 1.5); corda_((x, .1, z - .15), (x * .72 - .1, 0, .05 if abs(x) < 1 else -.05), .014, 'creme').poe()
    chuva(c, 260); nuvens3d(c, [(-4.5, 10, 3.2, 6), (5, 13, 1.2, 6)], '#e8eef2')

@cena(36)  # caracol + flor: o caracol que leva o jardim
def _(c):
    c.camera((.6, -9, 1.5), (0, 0, 2.1), 50); clima(c, 'mar-turquesa', chave=(-110, 40)); gramado(c, '#5fae7a', '#3f8a68', relevo(1.6, plano=4), flores=220, fcores=('branco', 'rosa', 'amarelo')); caracol('#e8cfa0', '#c8604a').rz(-62).poe(.1, .6, 0, 3.4)
    q = c.rnd
    for i, (x, y, h, k, tp, r) in enumerate(((.25, .75, 1.5, 'coral', 'girassol', .42), (.75, .9, 1.1, 'rosa', 'tulipa', .26), (-.2, .9, 1.0, 'branco', 'margarida', .3), (1.05, .7, .8, 'roxo', 'papoula', .24), (.5, .5, .7, 'amarelo', 'margarida', .24), (-.05, .55, .6, 'carmim', 'tulipa', .2))): flor(tp, h, k, r=r).rx(q.uniform(-8, 8)).ry((x - .4) * 22).poe(x, y, 2.05 - abs(x - .4) * .35)
    gente('bracos', 'mostarda', chapeu='palha', cchap='palha').poe(-1.9, -1.9, 0, rz=150); [borboleta(k, ab=50).rz(r).rx(-30).poe(x, y, z, .5) for k, r, x, y, z in (('laranja', 30, -1.2, 0, 3.6), ('azul', -40, 1.9, -.6, 3.1), ('amarelo', 80, 2.3, .8, 4.1))]; bosque(c, 12, (-20, 20, 12, 28), '#3f8a68')

@cena(37)  # máscara + gato: a máscara do lago
def _(c):
    c.camera((0, -10, 1.6), (0, 0, 2.6), 50); clima(c, 'floresta-noite', luz=.7, nevoa=(7, 38)); mar(c, '#16403c', 'marespelho'); mascara('triste', '#d8e6d4', 'ouro', 'petroleo', 2.35).rx(-16).poe(.1, 4, 1.75); [c.ponto(x, 4.6, 2.4, 'chama', 130, .3) for x in (-.9, 1.1)]; [halo(c, x, 3.2, 2.35, .9, '#ffd070', .55) for x in (-.85, 1.0)]
    gato('sentado', 'carvao').poe(.7, 4.1, 3.95, 1.5, rz=10); troncos(c, 26, (-12, 12, 8, 34), '#1c3230', fora=[(0, 6, 3)]); bote('#5a4632').poe(-1.1, -1.4, .02, 1.05, rz=-24); gente('guarda', 'carmim', item='guarda', citem='amarelo').poe(-1.1, -1.4, .15, rz=170); vagalumes(c, 60, ((-4, 4), (-4, 7), (.2, 5))); moldura(c, 'folhas', '#0c2622', lados='tt')

@cena(38)  # polvo + água-viva: o vendedor de águas-vivas
def _(c):
    c.camera((-.5, -9.2, 1.9), (0, 0, 2.7), 50); clima(c, 'poente-rosa', sol=(22, 5), chave=(-60, 26)); mar(c, '#6a6aa8', 'marcalmo'); pier(7, 3.2, .3, '#9a7a5a').rz(0).poe(.2, -4.6, 0)
    polvo('#d0586a', 'rosinha', rnd=RS(2)).rz(-12).poe(.85, .5, .38, 1.35); cartola(.36, '#2a2433', 'amarelo').ry(6).poe(.86, .55, 1.58)
    for i, (x, y, z, k) in enumerate(((-.3, .4, 3.5, 'rosa'), (.6, .9, 4.4, 'lilas'), (1.5, .6, 3.6, 'ciano'), (2.1, 1.2, 4.7, 'salmao'), (.0, 1.6, 5.5, 'amarelo'))): agua_viva(k, 7, .9, rnd=RS(i)).poe(x, y, z, .8); corda_((.85 + (x - .8) * .3, .3, 1.0), (x, y, z - .3), .009, 'creme', .1).poe(); c.ponto(x, y - .3, z, k, 9, .3)
    gente('segurando', 'cobalto', vestido=True, cabelo='trancas', ccab='cab_loiro', item='flor', citem='amarelo').poe(-1.1, -1.0, .35, rz=120); [agua_viva(k, 6, .8, rnd=RS(9)).poe(x, y, z, .6) for k, x, y, z in (('rosa', -3.4, 9, 6.5), ('ciano', -2.2, 14, 8.6), ('lilas', 4.4, 12, 7))]

@cena(39)  # tartaruga + gaiola: devagar se abre a gaiola
def _(c):
    c.camera((-1.2, -9, 1.4), (0, 0, 2.0), 50); clima(c, 'amarelo', chave=(-110, 34)); gramado(c, '#b8a040', '#94803a', relevo(2.6, plano=4), n=11000, alto=.2, flores=90); caminho(c, [(-7, -3.5), (-2.5, -1.2), (0, -.2), (3, 1.2), (6, 6), (4, 14)], 1.7, '#e8c98a')
    tartaruga('#7f9a50', '#8a6236').rz(-64).poe(0, .5, 0, 2.9); gaiola(.95, 2.1, aberta=True).rz(-30).poe(.2, .55, 1.15); passaro('carmim', pose='pousado').poe(.18, .55, 1.95, 1.1, rz=-40); tubo([(-.12, .55, 1.93), (.52, .55, 1.93)], .022, 'madeira', n=8).poe(); [tubo([(x, .55, 1.93), (.2, .55, 3.15)], .008, 'ouro', 'metal', 6).poe() for x in (-.1, .5)]
    [passaro(k, 'creme', p).rz(r).poe(x, y, z, e) for k, p, r, x, y, z, e in (('azul', 'voando', 110, -1.6, .2, 3.4, 1.), ('coral', 'planando', 80, 1.8, 1.4, 4.4, 1.1), ('turquesa', 'abaixo', 130, -.4, 2, 5.4, 1.1))]; gente('apontando', 'petroleo', chapeu='palha', cchap='palha').poe(-1.95, -1.4, 0, rz=140); bosque(c, 14, (-22, 22, 12, 30), '#8a8a3a')

@cena(40)  # balanço + envelope: balançar entre as cartas
def _(c):
    c.camera((0, -9.5, 1.6), (0, 0, 2.95), 51); clima(c, 'vinho-dourado', chave=(-60, 32), ceu=[(0, '#ffe2a0'), (.28, '#f2a860'), (.62, '#b4506a'), (1, '#4a2450')]); gramado(c, '#b08048', '#84503e', relevo(1.4, plano=6), n=9000, alto=.16, flores=30); c.ponto(-3.0, -2.8, 4.6, '#ffe8d4', 420, .8); c.ponto(1.6, -2.0, 4.4, '#fff4e4', 260, .7)
    A, L_, g = 33, 4.3, -20; pv = v3(-1.0, 1.3, 6.2); d = v3(math.cos(g * R2), math.sin(g * R2), 0) * math.sin(A * R2) + v3(0, 0, -math.cos(A * R2)); S = pv + d * L_; balanco(L_, .85, 'nogueira').rz(90).mv(0, 0, -L_).ry(-A).rz(g).poe(*pv); nuvem(4.4, '#ffd8c4', 5).poe(pv[0], pv[1] + .1, pv[2] - .75)
    gente('sentado', 'amarelo', vestido=True, cabelo='rabo', ccab='cab_ruivo', maoD=(.10, 0, .30), maoE=(-.10, 0, .30)).rx(-A * .8).poe(S[0], S[1], S[2] + .05, 1.5, rz=90 + g); caixa_correio('carmim').poe(-1.95, .3, 0, 1.15, rz=22); cachorro('sentado').poe(-1.05, -.7, 0, 1.15, rz=140)
    q = RS(3); cu = curva([(-1.95, .1, 1.7), (-1.2, 1.2, 2.35), (.2, 2.4, 2.0), (1.9, 3.0, 2.3), (2.5, 3.2, 4.0), (1.3, 3.4, 5.2), (3.0, 4.4, 6.6)], 16); [envelope(('#fff4e0', '#dfeaf4', '#ffdcd4')[i % 3], ('carmim', 'cobalto', 'jade')[i % 3]).rx(q.uniform(-35, 35)).ry(q.uniform(-35, 35)).rz(q.uniform(-30, 30)).poe(*(cu[int(len(cu) * (i + .6) / 14.5)] + q.uniform(-.16, .16, 3)), .52 + .02 * i) for i in range(14)]; bando(6, c.rnd, ((-6, 6), (14, 20), (5, 9))).poe()

@cena(41)  # olho + raposa: o planeta que olha
def _(c):
    c.camera((0, -9.5, .6), (0, 0, .9), 50); espaco(c, '#5a2f8a', '#150a30', ('#c070d8', '#3a2070'), .6); olho(2.4, 'ambar', None).rx(6).poe(0, 1.5, -.5); raposa('sentado').poe(.35, 1.1, 1.85, 1.5, rz=22); lua_crescente(.36).poe(-2.0, 3, 3.6); planeta(.42, 'turquesa', 'creme').poe(2.3, 5, 3.4)
    [no_.poe(x, y, z, e, 0, 0, r) for no_, x, y, z, e, r in ((pinheiro(1., '#2f6a5a'), -.75, 1.4, 1.72, .9, -20), (pinheiro(1., '#2f6a5a', 2), -1.15, 1.6, 1.45, .7, -28), (pinheiro(1., '#2f6a5a', 1), 1.25, 1.7, 1.42, .8, 30))]; estrelas3d(c, 26, ((-5, 5), (4, 9), (-5, 6)), (.04, .13)); A, R_ = np.meshgrid(np.linspace(0, 2 * math.pi, 121), np.linspace(3.0, 3.6, 7), indexing='ij'); pontos(c, 60, ((-4, 4), (0, 4), (-3, 3)), (.01, .03), '#ffd0ff')

@cena(42)  # cogumelo + pássaro: a vila dos cogumelos no mar
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 2.7), 50); clima(c, 'noite-ciano', chave=(-50, 40)); mar(c, '#17566a', 'marcalmo')
    for i, (x, y, r, h, k) in enumerate(((.7, 2, 1.7, 3.5, 'carmim'), (-1.7, 3.2, 1.15, 2.3, 'laranja'), (2.9, 4.5, 1.1, 2.9, 'violeta'), (-3.2, 7, 1.2, 3.6, 'carmim'), (-.6, .6, .55, 1.0, 'turquesa'))):
        cogumelo(r, h, k, sem=i).poe(x, y, -.25); [janela(.22 * r + .08, .28 * r + .10, 'nogueira').poe(x + dx * r * .2, y - r * .30 - .06, z) for dx, z in ((-.1, h * .22), (.35, h * .42))]; c.ponto(x, y - r * .9, h * .5, 'fogo', 26 * r, .2)
    passaro('coral', pose='pousado').poe(1.45, 1.55, 3.86, 1.5, rz=-40); passaro('amarelo', pose='voando').rz(70).poe(-1.6, 1.4, 4.4, 1.2); bote('#a8563a').poe(-.7, -1.7, .02, .95, rz=70); lanterna(.5).poe(-1.55, -1.95, .4); c.ponto(-1.55, -2.1, .7, 'fogo', 10, .1); vagalumes(c, 40, ((-4, 4), (-3, 6), (.4, 6)), '#fff0b0')

@cena(43)  # torre + xícara: a torre de chá
def _(c):
    c.camera((-.6, -11, 1.8), (.1, 0, 3.7), 52); clima(c, 'deserto', chave=(-105, 32)); mar(c, '#3f9a94'); q = RS(5); z = -.1; x = 0; cs = [('branco', 'cobalto'), ('coral', 'creme'), ('menta', 'petroleo'), ('mostarda', 'creme'), ('branco', 'carmim'), ('ceu', 'creme'), ('rosinha', 'carmim')]
    for i, (a, b) in enumerate(cs): e = 2.3 - i * .19; x += (q.uniform(-.16, .16) + .06 * (1 if i % 2 else -1)) * 1.1; xicara(a, b, pires=i % 2 == 0).rz(q.uniform(-70, 70) + (180 if i % 2 else 0)).ry(q.uniform(-4, 4)).poe(x, 1.5, z, e); z += .56 * e
    gente('bracos', 'carmim', chapeu='bone', cchap='cobalto').poe(x, 1.45, z + .02, 1., rz=10); fumaca([(x + .2, 1.6, z - .1), (x + .9, 1.6, z + .9), (x + .6, 1.8, z + 2.)], .06, .32, '#fff6ea', 9).poe(); espuma(c, 0, 1.5, 1.5, 1.4, 110); barco_papel().rz(24).poe(-2.1, -.8, .0, .55); [barco_papel(cor=k).rz(r).poe(x_, y, 0, .45) for k, r, x_, y in (('rosinha', -30, 2.4, 2.5), ('ceu', 50, -2.8, 5))]

@cena(44)  # casa + nuvem: a casa que mora na nuvem
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 3.0), 50); clima(c, 'lilas', chave=(-120, 40)); mar(c, '#8f80c0', 'marespelho'); nuvens3d(c, [(.2, 1.4, 3.3, 4.6), (1.3, 1.9, 3.2, 3.), (-1.1, 2., 3.2, 3.2)], '#fdf4fa'); casa('creme', 'coral').rz(18).poe(.45, 1.2, 4.95, 1.25); arvoreta(1.5, '#a85a9a', 2).poe(-.85, 1.4, 4.7)
    escada_corda((-.05, .55, 4.2), (-.05, .2, 2.3)).poe(); chuva(c, 420, ((-1.7, 2.1), (.3, 2.4), (0, 3.1)), '#e6dcff', .4, 0, r=.007); ilhota(.95, .28, '#e6d0c0', '#8fae7a', 2).poe(-.2, -1.0, -.05); gente('guarda', 'petroleo', item='guarda', citem='coral').poe(-.2, -1.1, .24, 1.05, rz=15); [toro(r, .014, '#e8e0ff', 'polido', 40, 5).poe(x, y, .02) for x, y, r in ((1.5, -.4, .3), (1.9, .8, .22), (-1.6, .5, .26), (.9, .2, .18))]

@cena(45)  # nuvem + barco: a nuvem amarrada ao barco
def _(c):
    c.camera((0, -10, 1.5), (0, 0, 2.9), 50); clima(c, 'noite-azul', chave=(-60, 44)); mar(c, '#1f3f7a', 'marcalmo'); lua_cheia(1.15).poe(2.0, 16, 8.4); halo(c, 2, 16.5, 8.4, 3.6, '#e8f0ff', .5); nuvens3d(c, [(-.3, 1.6, 4.3, 4.4, 20), (.8, 2.2, 4.8, 3.2, 100)], '#eef2ff'); c.ponto(-.2, -.6, 4.3, '#cfe0ff', 120, .6)
    bote('#a8563a').poe(.5, -1.0, .02, 1.25, rz=62); corda_((.0, -.75, .55), (-.3, 1.3, 3.8), .02, 'palha', .1).poe(); lanterna(.6).poe(1.25, -1.35, .42); c.ponto(1.25, -1.55, .75, 'fogo', 22, .1); gato('deitado', 'branco').poe(.3, -.9, .36, 1., rz=40)
    pontos(c, 34, ((-1.9, 1.7), (.8, 2.6), (.3, 3.6)), (.04, .10), '#ffe9a8', 'luz', 'estrela', sem=3); [esfera(.02, '#ffe9a8', 'luz', 6).poe(x, 1.7, z) for x in np.linspace(-1.6, 1.4, 7) for z in np.linspace(.5, 3.4, 6)]

@cena(46)  # avião de papel + baleia: revoada de papel e baleia
def _(c):
    c.camera((-1, -10.5, 3.0), (0, 0, 3.2), 52); clima(c, 'rosa-verde', chave=(-118, 40), nforca=.55); mar(c, '#2f9a86'); baleia('#5a7fa8', 'creme').rz(-64).rx(-4).ry(8).poe(.9, 5.5, 5.0, 1.0); aviao_papel('#fffaf0').rz(-60).ry(-6).poe(-.3, .3, 2.0, 2.5); gente('guarda', 'coral', item='guarda', citem='amarelo', cabelo='longo', ccab='cab_ruivo').poe(-.15, .25, 2.12, 1.0, rz=-50)
    [aviao_papel(k).rz(r).ry(-10).poe(x, y, z, e) for k, r, x, y, z, e in (('rosinha', -60, 2.6, 2, 2.0, .6), ('ceu', -64, -2.7, 4, 5.8, .7), ('creme', -58, 3.4, 8, 8.4, .9), ('amarelo', -62, -2.4, 9, 8.8, .8))]; nuvens3d(c, [(-6, 18, 5, 6), (6, 22, 9, 6)]); bando(6, c.rnd, ((-6, 6), (12, 18), (2, 6)), cor='branco').poe()

@cena(47)  # planeta + balanço: o balanço pendurado no planeta
def _(c):
    c.camera((0, -10, 1.3), (0, 0, 3.4), 52); clima(c, 'azul-claro', chave=(-120, 40)); gramado(c, '#8fae5a', '#6a944a', relevo(1.4, plano=5), flores=260); planeta(1.7, '#f0a07a', 'creme', 'ceu', 22).poe(.3, 4, 6.7); [corda_((x, 3.6, 5.3), (x * 1. - .0, 1.4, .95), .018, 'palha').poe() for x in (-.1, .72)]
    caixa(1.1, .32, .06, 'madeira', 'madeira', .015).poe(.31, 1.4, .92); gato('sentado', 'carvao', 'branco').poe(.12, 1.4, .97, 1.15, rz=25); passaro('coral', pose='pousado').poe(.62, 1.4, .97, .8, rz=30); esfera(.3, 'prata', 'lua_', 26).poe(-2.4, 7, 9.0); esfera(.2, 'mostarda', 'cetim', 22).poe(3.0, 6, 5.2); bosque(c, 16, (-20, 20, 14, 30), '#6f9a4a'); [borboleta(k, ab=40).rz(r).rx(-25).poe(x, y, z, .45) for k, r, x, y, z in (('azul', 30, -1.4, -.4, 1.6), ('laranja', -30, 1.9, -.8, 2.2))]

@cena(48)  # raposa + relógio: a guardiã das horas
def _(c):
    c.camera((0, -9.5, 1.9), (0, 0, 2.3), 50); clima(c, 'floresta-noite', chave=(-55, 44), nevoa=(8, 40)); mar(c, '#1c4a48', 'marespelho'); ilhota(2.9, .5, '#4a4636', '#3f6a48', 3, praia=.9).poe(.1, 1.6, -.1); raposa('deitado').rz(-46).poe(.0, 1.7, .32, 4.6); relogio_bolso(.9, cor='#ffeec0', ac='aceso').rz(-6).poe(1.45, .1, 1.35); halo(c, 1.45, .9, 1.4, 1.9, '#ffdc90', .5); c.ponto(.9, -.6, 1.7, 'chama', 46, .3)
    corrente([(1.45, .1, 2.35), (.4, .3, 2.3), (-.6, .4, 1.2), (-1.4, .2, .6), (-2.1, -.4, .3)], .05).poe(); troncos(c, 22, (-11, 11, 7, 30), '#1f3835', fora=[(0, 5, 3)]); vagalumes(c, 60, ((-4, 4), (1.5, 8), (.2, 5)), sem=4); junco(18, 1.3, '#4a7a50').poe(-2.6, -.6, .0); junco(14, 1.1, '#4a7a50', 3).poe(2.8, -.9, .0)

@cena(49)  # ampulheta + montanha: a montanha que vira tempo
def _(c):
    c.camera((0, -10.5, 2.0), (0, 0, 3.4), 52); clima(c, 'poente-rosa', sol=(-28, 6), chave=(-60, 24)); mar(c, '#5f6aa8', 'marcalmo'); ampulheta(2., cheia=.10).poe(.15, 2, -.1, 3.15); pico(2.1, 1.25, '#5f6a9a', '#fff6f2', .5, 3, n=(120, 70), base='#5f8a5a').poe(.15, 2, .42); [pinheiro(h, '#2f5a4a', i).poe(x, y, .5) for i, (x, y, h) in enumerate(((-.75, 1.05, .5), (-.45, .8, .4), (.8, 1.0, .55), (1.1, 1.3, .4)))]
    bote('#8a4a3a').poe(-1.7, -1.6, .02, 1., rz=-40); gente('apontando', 'amarelo', chapeu='palha', cchap='palha').poe(-1.7, -1.6, .15, rz=165); bando(8, c.rnd, ((-5, 6), (12, 18), (5, 10))).poe(); nuvens3d(c, [(5, 18, 3.4, 5), (-6, 22, 7.5, 6)], '#ffd8cc')

@cena(50)  # ponte + caracol: atravessar sem pressa
def _(c):
    c.camera((-1.5, -10.5, 1.5), (0, 0, 2.3), 50); clima(c, 'amarelo', chave=(-120, 34)); h = lambda X, Y: relevo(1.6, plano=5)(X, Y) - .9 * np.exp(-((X - .3 * np.sin(Y * .4)) / 1.7) ** 2); gramado(c, '#a8a848', '#83893a', h, n=8000, flores=140); A, B = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(-14, 60, 120), indexing='ij'); grade(A * 1.5 + .3 * np.sin(B * .4), B, 0 * A - .42, '#6fb0b8', 'marespelho').poe()
    ponte_arco(5.4, 1.7, 1.55, '#c9a876').poe(0, .6, -.45); caracol('#ecd0a0', '#7a4a8a', 'amarelo').rz(-74).ry(3).poe(.15, .6, 1.22, 2.9); casa('coral', 'petroleo').rz(-12).ry(6).poe(1.0, .75, 3.15, .62); gente('sentado', 'cobalto', cabelo='coques').poe(1.5, -.25, 1.15, .85, rz=-20); [no(c, junco(12, .9, '#8a9a3a', i), x, y) for i, (x, y) in enumerate(((-1.6, -2.4), (1.9, -1.8), (-2.0, 2.6)))]
    no(c, salgueiro(4.2, '#8a9a3a', '#e0d860', 3), 3.6, 4.6); bosque(c, 12, (-22, 22, 14, 30), '#9a9a3a')

@cena(51)  # cervo + escada: a escada que nasce dos chifres
def _(c):
    c.camera((0, -10.5, 1.5), (0, 0, 3.5), 52); clima(c, 'vinho-dourado', sol=(16, 7)); mar(c, '#5a2a44', 'marespelho'); ilhota(1.9, .35, '#8a5a4a', '#6a5a3a', 2).poe(-.4, 1.6, -.1); cervo('parado', cor='#9a5a34').rz(-78).poe(-.3, 1.5, .22, 2.2)
    e = escada(7.5, .55, 'palha', .34); e.rx(-9).ry(9).poe(-1.35, 1.35, 3.35); gente('subindo', 'coral', mochila='nogueira').poe(-.86, 1.75, 6.1, .85, rz=180); nuvens3d(c, [(-.6, 3.6, 10.4, 6), (3.6, 9, 9, 6), (-5.5, 10, 7.2, 6)], '#f0a080')
    bote('#7a3a34').poe(1.5, -1.7, .02, .95, rz=48); gente('apontando', 'petroleo', cabelo='chanel').poe(1.5, -1.7, .14, rz=170); bando(9, c.rnd, ((-5, 5), (12, 18), (4, 8))).poe(); c.luz(-150, 30, '#ffc8a0', .9, 15)

@cena(52)  # água-viva + espiral: a noite em que ela pousou na vila
def _(c):
    c.camera((0, -11, 1.5), (0, 0, 4.0), 54); clima(c, 'roxo-noite', chave=(-60, 40)); terreno(c, relevo(1.6, plano=6), '#473573', '#302555'); agua_viva('#ffb0e0', 13, 1.7, rnd=RS(6)).poe(.2, 5, 6.9, 3.3); c.ponto(.2, 3, 5.6, '#ff9ae0', 420, .8); halo(c, .2, 5.6, 7.0, 4.6, '#e080ff', .28)
    t = np.linspace(0, 1, 220); [tubo(np.stack([.2 + np.cos(t * 26 + k * math.pi) * (.35 + 1.9 * t), 5 + np.sin(t * 26 + k * math.pi) * (.35 + 1.9 * t), 6.2 - 5.4 * t], 1), list(.05 * (1 - t) + .012), ('#ffd0f0', '#c0a0ff')[k], 'luzf', 5).poe() for k in (0, 1)]; vila(c, 11, (-4.4, 4.6, 2.2, 8), 3, (.55, .8), fora=[(.2, 5, 1.6)])
    gente('parado', 'creme', vestido=True, cabelo='longo').poe(-.5, -2.3, 0, 1., rz=172); gato('sentado', 'branco').poe(.15, -2.4, 0, .9, rz=160)

@cena(53)  # escada + cadeira: a escada feita de cadeiras
def _(c):
    c.camera((-1, -10.5, 1.8), (.1, 0, 3.8), 54); clima(c, 'noite-ciano', chave=(-65, 42)); mar(c, '#17566e', 'marespelho'); ks = ['madeira', 'carmim', 'petroleo', 'mostarda', 'creme', 'coral', 'cobalto', 'nogueira', 'turquesa', 'rosa', 'mogno']
    for i in range(11): a = i * .42 - 1.5; cadeira(ks[i], 1., None if i % 2 else 'creme').rz(math.degrees(-a) + 60 + i * 9).ry((-1) ** i * 5).poe(.1 + math.cos(a) * (1.75 - .09 * i), 1.6 + math.sin(a) * 1.2, -.08 + i * .60, 1.25)
    lua_cheia(1.0).poe(-.4, 6, 9.4); halo(c, -.4, 6.6, 9.4, 3.0, '#e8ffff', .55); gente('subindo', 'amarelo').poe(1.75, 1.6, 2.7, .95, rz=150); bote('#a8563a').poe(-1.5, -1.6, .02, 1., rz=-50); gente('guarda', 'coral', item='guarda', citem='creme').poe(-1.5, -1.6, .14, rz=170); estrelas3d(c, 24, ((-6, 7), (9, 14), (3, 12)), (.04, .13))

@cena(54)  # estrela + ampulheta: a estrela que caiu na hora certa
def _(c):
    c.camera((.6, -9.5, 2.2), (0, 0, 2.2), 50); clima(c, 'deserto', sol=(-24, 9), chave=(-70, 26)); dunas(c, '#e0a860', '#c07c46', 4., plano=3.4, sem=5); h = estrela(1.75, '#ffd050', 'aceso', e=.3).ry(24).rx(-10); no(c, h, .5, 2.4, dz=1.05); c.ponto(.5, .8, 1.6, 'fogo', 120, .5); halo(c, .5, 1.6, 1.3, 3.2, '#ffc860', .35)
    fumaca([(1.2, 3, 2.6), (2.4, 4, 5), (4.6, 6, 9)], .10, .9, '#ffe0b0', 22, ac='nuvem').poe(); ampulheta(.95).rz(20).poe(-1.35, -.4, .05, 1.15); gente('ajoelhado', 'petroleo', chapeu='palha', cchap='palha').poe(-2.05, -.9, 0, rz=60); q = c.rnd; [no(c, estrela(.1, '#ffe08a', 'luzf'), q.uniform(-3, 3), q.uniform(-2.5, 2), dz=.08, rx=q.uniform(-60, 60), rz=q.uniform(0, 90)) for _ in range(14)]; no(c, cacto(1.5), 3.2, 5.2); no(c, cacto(1.1, sem=3), -3.8, 6)

@cena(55)  # balão + porta: a porta de onde saem os balões
def _(c):
    c.camera((0, -10, 1.6), (0, 0, 3.2), 52); clima(c, 'lilas', chave=(-120, 40)); h = lambda X, Y: relevo(1.4, plano=4)(X, Y) + 2.3 * np.exp(-((X + .9) ** 2 + (Y - 5) ** 2) / 7); gramado(c, '#8fae84', '#6f9070', h, flores=170, fcores=('branco', 'lilas', 'rosa'))
    porta('coral', 112, luz='#fff0d0', arco=True, w=1.25, h=2.2).rz(8).poe(-.9, 1.6, .12); c.ponto(-.8, .5, 1.3, 'chama', 60, .3); q = c.rnd
    for x, y, z, r, a, b in ((-.6, .3, 1.35, .26, 'coral', 'creme'), (.35, .4, 2.3, .42, 'mostarda', 'creme'), (1.5, 1.6, 3.4, .66, 'petroleo', 'creme'), (-.4, 3, 5.2, .9, 'carmim', 'rosinha'), (2.4, 6, 7.3, 1.2, 'laranja', 'creme'), (-3.4, 8, 8.2, 1.2, 'turquesa', 'creme')): balao_ar(a, b, 1.).poe(x, y, z, r)
    gente('parado', 'amarelo', cabelo='coque').poe(1.35, -1.5, 0, rz=150); cachorro('parado', 'creme').poe(1.95, -1.4, 0, .9, rz=160); bosque(c, 10, (-20, 20, 14, 28), '#7f9a7a')

@cena(56)  # garrafa + peixe: a casa engarrafada no fundo do mar
def _(c):
    c.camera((0, -9.5, 1.9), (0, 0, 2.4), 52); submerso(c, '#1a5a8a', '#0a2a4a', '#8fd0e8', '#8a9aa0', 26, 60, 5, 12, 2, 3.4, 40); garrafa(1.8, '#e6fbff').rz(0).ry(80).poe(-2.0, 1.3, .92, 2.35); ilha_voadora(.75, .3, '#6fa05a', franja=False).poe(-.25, 1.25, .62); casa('creme', 'coral').rz(22).poe(-.5, 1.3, .72, .72); arvoreta(1.0, '#6faa4a', 3).poe(.25, 1.45, .74); c.ponto(-.2, .7, 1.4, 'fogo', 50, .2); gente('sentado', 'amarelo').poe(.12, .85, .72, .42)
    for x, y, z, k, k2, r, e in ((-1.9, .1, 2.9, 'laranja', 'creme', 60, 1.0), (1.7, .4, 3.4, 'amarelo', 'branco', -70, .9), (-.4, 2.5, 4.4, 'coral', 'creme', 80, 1.2), (2.3, -.8, 1.7, 'rosa', 'creme', -60, .8), (-2.4, 3, 5.8, 'ciano', 'branco', 75, 1.1)): peixe(k, k2).rz(r).poe(x, y, z, e)

@cena(57)  # relógio + nuvem: a fábrica de nuvens das três horas
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 3.1), 52); clima(c, 'rosa-verde', chave=(-118, 38)); xadrez(c, '#fff0e6', '#7fae8a'); r = relogio(1.7, '#fff6e2', 'ouro', 3, 0, e=.5); r.poe(0, 2, 3.6); casa_ = caixa(2.5, 1.2, 1.9, 'mogno', 'polido', .05) + caixa(2.9, 1.4, .3, 'mogno', 'polido', .05) + caixa(2.9, 1.4, .22, 'mogno', 'polido', .05).mv(0, 0, 1.8); casa_.poe(0, 2.1, 0); porta('creme', 100, w=.75, h=1.25, luz='#fff4d8', moldura='ouro').poe(0, 1.42, .32)
    nuvens3d(c, [(-.5, .3, .75, 1.1), (-1.6, -.4, 1.5, 1.6, 40), (-2.4, .8, 3.3, 2.2, 80), (-1.4, 3.4, 6.3, 3.0, 10), (1.8, 4.6, 7.8, 4.0, 60)], '#fffaf6'); gente('sentado', 'petroleo', chapeu='cartola', cchap='carvao').poe(1.0, 1.55, 3.62, .85, rz=25); gente('acenando', 'coral', vestido=True, cabelo='longo', ccab='cab_loiro').poe(1.6, -1.2, 0, rz=160)

@cena(58)  # pena + lua: viajar numa pena até a lua do dia
def _(c):
    c.camera((0, -9.5, 3.9), (0, 0, 3.55), 52); clima(c, 'azul-claro', chave=(-60, 42), ceu=[(0, '#e2f1fa'), (.3, '#86c0e8'), (1, '#2a6cb0')]); mar_nuvens(c, -1.0, 60, (-26, 26, 0, 70), '#ffffff', '#b4d2ea', 3); [pico(4.2, 3.6, '#7a98b8', sem=i).poe(x, y, -1.6, e) for i, (x, y, e) in enumerate(((-7, 22, 1.), (9, 28, 1.3)))]
    f = lambda t: v3(-2.75 + t * 5.3, 0, 2.55 + t * 1.55 + .9 * (t - .35) ** 2); pena('#e8584a', 5.55, 1.25, '#ffc648', -.13).ry(74).rx(-50).poe(-2.75, 0, 2.62); P1, P2 = f(.47), f(.24); c.ponto(-2.8, -3.2, 5.4, '#fff0e0', 380, .8)
    gente('sentado', 'petroleo', chapeu='bone', cchap='amarelo', cachecol='amarelo', maoD=(.05, -.25, .05)).poe(P1[0], P1[1] - .06, P1[2] + .06, 1.35, rz=62); gato('sentado', 'carvao').poe(P2[0], P2[1] + .02, P2[2] + .04, 1.2, rz=50); lua_cheia(1.5, '#f4f7fb').poe(*em(c, .76, .19, 20)); [passaro('branco', '#f4f8fc', pose=k).rz(100).poe(x, y, z, .95) for x, y, z, k in ((1.2, 2.6, 5.9, 'voando'), (-.3, 3.4, 6.3, 'planando'), (2.6, 1.9, 2.2, 'voando'))]

@cena(59)  # degraus + guarda-chuva: a maré dos guarda-chuvas
def _(c):
    c.camera((-.4, -9.8, 4.1), (.1, 0, 1.75), 51); clima(c, 'cinza-ambar', chave=(-62, 34), ceu=[(0, '#ffdf9c'), (.22, '#dcb88c'), (.6, '#78849a'), (1, '#39435a')]); mar(c, '#4f6a74', 'marcalmo'); degraus(12, 2.6, .5, .27, '#dccba8').rz(54).poe(-.55, -2.5, -.75); c.ponto(-3.2, -3.0, 5.0, '#ffe8cc', 420, .8)
    B = [(1.25, .2, 'carmim', 1.25, 8), (-.75, 3.0, 'mostarda', .95, -9), (3.0, 3.8, 'turquesa', 1.0, 9), (.9, 6.4, 'coral', 1.05, -8), (-3.6, 8.5, 'cobalto', 1.1, 10), (4.6, 10, 'amarelo', 1.1, -8), (.2, 13, 'carmim', 1.1, 8), (-6.5, 15, 'jade', 1.2, 10), (3.4, 18, 'coral', 1.2, 6)]
    for i, (x, y, k, r, a) in enumerate(B): guarda_chuva(k, r, '#fff0d8', 1., .62).rx(180).ry(a).poe(x, y, r * 1.76); (i and lanterna(.42).poe(x + math.sin(a * R2) * .1 + .12, y - .04, r * 1.76 - .42)); (i and c.ponto(x + .1, y - .2, r * 1.76 - .2, 'fogo', 10, .06))
    gente('sentado_chao', 'amarelo', chapeu='palha', item='lanterna').poe(1.10, -.05, .14, 1.25, rz=-35); gato('sentado', 'laranja', 'creme').poe(-.72, 2.75, .16, 1.35, rz=25); gente('apontando', 'coral', cabelo='trancas', ccab='cab_ruivo').poe(-.55 - .81 * 1.25, -2.5 + .59 * 1.25, .06, 1.15, rz=125); bando(6, c.rnd, ((-6, 6), (14, 20), (5, 9))).poe()

