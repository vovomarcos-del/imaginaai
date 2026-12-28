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
    polvo('#d0586a', 'rosinha', rnd=RS(2)).rz(-12).poe(.85, .5, .38, 1.35); cartola(.36, '#2a2433', 'amarelo').ry(6).poe(.86, .55, 1.58); q = RS(3)
    for i, (x, y, z, k) in enumerate(((-.3, .4, 3.5, 'rosa'), (.6, .9, 4.4, 'lilas'), (1.5, .6, 3.6, 'ciano'), (2.1, 1.2, 4.7, 'salmao'), (.0, 1.6, 5.5, 'amarelo'))): agua_viva(k, 7, .9, rnd=RS(i)).poe(x, y, z, .8); corda_((.85 + (x - .8) * .3, .3, 1.0), (x, y, z - .3), .009, 'creme', .1).poe(); c.ponto(x, y - .3, z, k, 9, .3)
    gente('segurando', 'cobalto', vestido=True, cabelo='trancas', ccab='cab_loiro', item='balao' if False else 'flor', citem='amarelo').poe(-1.1, -1.0, .35, rz=120); [agua_viva(k, 6, .8, rnd=RS(9)).poe(x, y, z, .6) for k, x, y, z in (('rosa', -3.4, 9, 6.5), ('ciano', -2.2, 14, 8.6), ('lilas', 4.4, 12, 7))]

@cena(39)  # tartaruga + gaiola: devagar se abre a gaiola
def _(c):
    c.camera((-1.2, -9, 1.4), (0, 0, 2.0), 50); clima(c, 'amarelo', chave=(-110, 34)); gramado(c, '#b8a040', '#94803a', relevo(2.6, plano=4), n=11000, alto=.2, flores=90); caminho(c, [(-7, -3.5), (-2.5, -1.2), (0, -.2), (3, 1.2), (6, 6), (4, 14)], 1.7, '#e8c98a')
    tartaruga('#7f9a50', '#8a6236').rz(-64).poe(0, .5, 0, 2.9); gaiola(.95, 2.1, aberta=True).rz(-30).poe(.2, .55, 1.15); passaro('carmim', pose='pousado').poe(.15, .55, 1.95, 1.1, rz=-40)
    [passaro(k, 'creme', p).rz(r).poe(x, y, z, e) for k, p, r, x, y, z, e in (('azul', 'voando', 110, -1.6, .2, 3.4, 1.), ('coral', 'planando', 80, 1.8, 1.4, 4.4, 1.1), ('turquesa', 'abaixo', 130, -.4, 2, 5.4, 1.1))]; gente('apontando', 'petroleo', chapeu='palha', cchap='palha').poe(-1.95, -1.4, 0, rz=140); bosque(c, 14, (-22, 22, 12, 30), '#8a8a3a')

@cena(40)  # balanço + envelope: balançar entre as cartas
def _(c):
    c.camera((.8, -9.5, 2.4), (0, 0, 3.1), 50); clima(c, 'vinho-dourado', sol=(-14, 6)); gramado(c, '#6a4a3a', '#4f3432', relevo(3., plano=2), n=5000, alto=.25); serra(c, 50, 9, '#7a3f50'); M = balanco(7.2, .72, 'nogueira'); M.mv(0, 0, -7.2).rx(24).poe(.1, -.2, 9.0); s, k = math.sin(24 * R2), math.cos(24 * R2)
    gente('sentado', 'amarelo', vestido=True, cabelo='rabo', maoD=(.10, 0, .30), maoE=(-.10, 0, .30)).rx(18).poe(.1, -.15 + 7.2 * s * 1.0, 9.0 - 7.2 * k + .04, 1.15); q = RS(3)
    for i in range(16): envelope('marfim', ('carmim', 'cobalto')[i % 2]).rx(q.uniform(-50, 50)).ry(q.uniform(-40, 40)).rz(q.uniform(-60, 60)).poe(q.uniform(-3.4, 3.4), q.uniform(-1, 7), q.uniform(.6, 7.4), q.uniform(.4, .75))
    nuvens3d(c, [(0, .6, 9.2, 6)], '#f0a878'); c.luz(-150, 30, '#ffd0a0', .9, 15)

@cena(41)  # olho + raposa: o planeta que olha
def _(c):
    c.camera((0, -9.5, .6), (0, 0, .9), 50); espaco(c, '#5a2f8a', '#150a30', ('#c070d8', '#3a2070'), .6); olho(2.4, 'ambar', None).rx(6).poe(0, 1.5, -.5); raposa('sentado').poe(.35, 1.1, 1.85, 1.5, rz=22); lua_crescente(.36).poe(-2.0, 3, 3.6); planeta(.42, 'turquesa', 'creme').poe(2.3, 5, 3.4)
    [no_.poe(x, y, z, e, 0, 0, r) for no_, x, y, z, e, r in ((pinheiro(1., '#2f6a5a'), -.75, 1.4, 1.72, .9, -20), (pinheiro(1., '#2f6a5a', 2), -1.15, 1.6, 1.45, .7, -28), (pinheiro(1., '#2f6a5a', 1), 1.25, 1.7, 1.42, .8, 30))]; estrelas3d(c, 26, ((-5, 5), (4, 9), (-5, 6)), (.04, .13)); A, R_ = np.meshgrid(np.linspace(0, 2 * math.pi, 121), np.linspace(3.0, 3.6, 7), indexing='ij'); pontos(c, 60, ((-4, 4), (0, 4), (-3, 3)), (.01, .03), '#ffd0ff')

@cena(42)  # cogumelo + pássaro: a vila dos cogumelos no mar
def _(c):
    c.camera((0, -10, 1.7), (0, 0, 2.7), 50); clima(c, 'noite-ciano', chave=(-50, 40)); mar(c, '#17566a', 'marcalmo')
    for i, (x, y, r, h, k) in enumerate(((.7, 2, 1.7, 3.5, 'carmim'), (-1.7, 3.2, 1.15, 2.3, 'laranja'), (2.9, 4.5, 1.1, 2.9, 'violeta'), (-3.2, 7, 1.2, 3.6, 'carmim'), (-.6, .6, .55, 1.0, 'turquesa'))):
        cogumelo(r, h, k, sem=i).poe(x, y, -.25); s = h * .085; [janela(.22 * r + .08, .28 * r + .10, 'nogueira').poe(x + dx * r * .2, y - r * .30 - .06, z) for dx, z in ((-.1, h * .22), (.35, h * .42))]; c.ponto(x, y - r * .9, h * .5, 'fogo', 26 * r, .2)
    passaro('coral', pose='pousado').poe(.9, 1.3, 4.45, 1.5, rz=-40); passaro('amarelo', pose='voando').rz(70).poe(-1.6, 1.4, 4.4, 1.2); bote('#a8563a').poe(-.7, -1.7, .02, .95, rz=70); lanterna(.5).poe(-1.55, -1.95, .4); c.ponto(-1.55, -2.1, .7, 'fogo', 10, .1); vagalumes(c, 40, ((-4, 4), (-3, 6), (.4, 6)), '#fff0b0')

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
    veleiro('#8a4a3a', 'creme').rz(-14).poe(1.6, 5.5, -.1, .55) if False else None; bote('#a8563a').poe(.5, -1.0, .02, 1.25, rz=62); corda_((.0, -.75, .55), (-.3, 1.3, 3.8), .02, 'palha', .1).poe(); lanterna(.6).poe(1.25, -1.35, .42); c.ponto(1.25, -1.55, .75, 'fogo', 22, .1); gato('deitado', 'branco').poe(.3, -.9, .36, 1., rz=40)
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
    c.camera((0, -10.5, 2.0), (0, 0, 3.4), 52); clima(c, 'poente-rosa', sol=(-28, 6), chave=(-60, 24)); mar(c, '#5f6aa8', 'marcalmo'); ampulheta(2., cheia=.45).poe(.15, 2, -.1, 3.15); pico(2.1, 1.5, '#5f6a9a', '#fff6f2', .5, 3, n=(120, 70), base='#5f8a5a').poe(.15, 2, .42); [pinheiro(h, '#2f5a4a', i).poe(x, y, .5) for i, (x, y, h) in enumerate(((-.75, 1.05, .5), (-.45, .8, .4), (.8, 1.0, .55), (1.1, 1.3, .4)))]
    bote('#8a4a3a').poe(-1.7, -1.6, .02, 1., rz=-40); gente('apontando', 'amarelo', chapeu='palha', cchap='palha').poe(-1.7, -1.6, .15, rz=165); bando(8, c.rnd, ((-5, 6), (12, 18), (5, 10))).poe(); nuvens3d(c, [(5, 18, 3.4, 5), (-6, 22, 7.5, 6)], '#ffd8cc')
