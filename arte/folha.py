# -*- coding: utf-8 -*-
"""Folha de teste de modelos: python folha.py saida.jpg colunas espaco altura expr1 ;; expr2 ..."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
def folha(saida, pecas, col=6, esp=1.3, alt=1.5, larg=1200, am=20, vista=(0, 14), fundo='#b9c4cc', z0=0):
    lin_ = math.ceil(len(pecas) / col); W = col * esp; Hh = lin_ * alt
    c = Cena(0, larg, int(larg * Hh / W)); c.ceu([(0, fundo), (1, clarear(fundo, .4))], forca=.75, chao=lin(fundo)); c.luz(-40, 45, '#fff0dc', 2.6, 6)
    for i, p in enumerate(pecas):
        x = (i % col - (col - 1) / 2) * esp; z = (lin_ - 1 - i // col) * alt
        p.poe(x, 0, z + z0); caixa(esp * .96, 1.2, .03, '#8f9aa3', b=.005).poe(x, .1, z - .03)
    cam = c.s.camera; c.camera((math.sin(vista[0] * R2) * 30, -math.cos(vista[0] * R2) * 30, Hh / 2 + math.tan(vista[1] * R2) * 30), (0, 0, Hh / 2 - .03)); cam.data.type = 'ORTHO'; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.ortho_scale = W
    r = c.render(f'/tmp/folha{os.getpid()}.exr', am); import pintura, cv2; cv2.imwrite(saida, (pintura.cor_final(np.nan_to_num(r['img']), dict(c.pos, contraste=1)) * 255).astype('uint8')[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
