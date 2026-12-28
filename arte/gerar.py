# -*- coding: utf-8 -*-
"""Gera as cartas.

  python gerar.py previa 0-14 saida.jpg      folha de prévias (rápida, para conferir)
  python gerar.py final 0-249 ../cartas      imagens finais em webp (pula as que já existem)
  python gerar.py folhas ../cartas ../docs/cartas   folhas com todas as cartas prontas
"""
import sys, os, time, traceback, importlib, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from nucleo import Cena
import pintura

CENAS = {}
def cena(n):
    def d(f): CENAS[n] = f; return f
    return d
def carrega():
    sys.modules['gerar'] = sys.modules[__name__]
    for a in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cenas_*.py'))): importlib.import_module(os.path.basename(a)[:-3])
def ids(s):
    r = []
    for p in s.split(','): a, _, b = p.partition('-'); r += range(int(a), int(b or a) + 1)
    return r

def carta(n, larg, amostras, W2, forte=1., tmp='/tmp'):
    c = Cena(n, larg, larg * 3 // 2); CENAS[n](c); r = c.render(f'{tmp}/c{os.getpid()}.exr', amostras)
    for k in ('img', 'normal', 'mist', 'prof'): r[k] = np.nan_to_num(r[k], posinf=1e4)
    return pintura.pinta(r, W2, n + 1, forte)

def previa(lista, saida, larg=320, am=12, W2=400, col=5):
    ims = []
    for n in lista:
        t = time.time()
        try: im = carta(n, larg, am, W2)
        except Exception as e: print(n, 'ERRO', repr(e)[:200], [(os.path.basename(x.filename), x.lineno) for x in traceback.extract_tb(e.__traceback__)[-3:]]); im = np.full((W2 * 3 // 2, W2, 3), 90, np.uint8)
        im = im.copy(); cv2.putText(im, str(n), (8, 30), 0, .9, (0, 0, 0), 5); cv2.putText(im, str(n), (8, 30), 0, .9, (255, 255, 255), 2); ims.append(im); print(n, round(time.time() - t, 1), flush=True)
    while len(ims) % col: ims.append(np.zeros_like(ims[0]))
    f = np.concatenate([np.concatenate(ims[i:i + col], 1) for i in range(0, len(ims), col)]); cv2.imwrite(saida, f[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])

def salva(im, saida, n):
    """grava a carta em dois tamanhos: 800x1200 (zoom) e p/ 400x600 (mão e mesa)"""
    from PIL import Image
    os.makedirs(os.path.join(saida, 'p'), exist_ok=True)
    pq = cv2.resize(im, (400, 600), interpolation=cv2.INTER_AREA)
    for a, f, q in ((pq, os.path.join(saida, 'p', f'{n:03d}.webp'), 82), (im, os.path.join(saida, f'{n:03d}.webp'), 82)):
        Image.fromarray(a).save(f + '.tmp', 'WEBP', quality=q, method=6); os.replace(f + '.tmp', f)

def final(lista, saida, larg=600, am=28, W2=800):
    os.makedirs(saida, exist_ok=True)
    for n in lista:
        if os.path.exists(os.path.join(saida, f'{n:03d}.webp')): continue
        t = time.time()
        try: salva(carta(n, larg, am, W2), saida, n); print(n, round(time.time() - t, 1), flush=True)
        except Exception as e: print(n, 'ERRO', repr(e)[:200], [(os.path.basename(x.filename), x.lineno) for x in traceback.extract_tb(e.__traceback__)[-3:]], flush=True)

def folha(lista, cartas, saida, col=8, L=240, m=18):
    """folha com várias cartas prontas e o número que elas têm no jogo (de 1 a 250)"""
    from PIL import Image, ImageDraw, ImageFont
    H = L * 3 // 2; pe = 30; lin_ = -(-len(lista) // col); f = Image.new('RGB', (col * (L + m) + m, lin_ * (H + pe + m) + m), '#efe5d8'); d = ImageDraw.Draw(f); fonte = ImageFont.load_default(20)
    masc = Image.new('L', (L * 2, H * 2)); ImageDraw.Draw(masc).rounded_rectangle((0, 0, L * 2 - 1, H * 2 - 1), 28, fill=255); masc = masc.resize((L, H))
    for i, n in enumerate(lista):
        x, y = m + i % col * (L + m), m + i // col * (H + pe + m)
        f.paste(Image.open(os.path.join(cartas, 'p', f'{n:03d}.webp')).convert('RGB').resize((L, H), Image.LANCZOS), (x, y), masc); d.text((x + L // 2, y + H + 6), str(n + 1), '#4a3558', fonte, anchor='ma')
    f.save(saida, quality=86, optimize=True)

def folhas(cartas, saida, por=32):
    os.makedirs(saida, exist_ok=True); todas = list(range(250))
    for i in range(0, 250, por): folha(todas[i:i + por], cartas, os.path.join(saida, f'cartas-{i // por + 1}.jpg'))

if __name__ == '__main__':
    modo, quais, saida = sys.argv[1:4]
    if modo == 'folhas': folhas(quais, saida); sys.exit()
    carrega()
    if modo == 'previa': previa(ids(quais), saida, col=int(sys.argv[4]) if len(sys.argv) > 4 else 5)
    else: final(ids(quais), saida)
