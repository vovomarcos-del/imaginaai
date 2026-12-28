# Como as cartas são feitas

Cada carta é uma cena em 3D escrita em Python: os modelos (gente, bichos, objetos, cenários) são construídos por código, o Blender calcula a luz e um programa próprio refaz a imagem com pinceladas, como se fosse pintada. Nada é copiado de outro jogo nem de banco de imagens.

## Refazer uma carta

Precisa do Python 3.13. Não precisa instalar o Blender: ele vem no pacote `bpy`.

```
cd arte
python -m venv venv && . venv/bin/activate
pip install -r requirements.txt

python gerar.py previa 16-20 folha.jpg     # prévia rápida, várias cartas numa folha
rm ../cartas/016.webp                      # apague a carta que quer refazer
python gerar.py final 16 ../cartas         # imagem final, nos dois tamanhos
python gerar.py folhas ../cartas ../docs/cartas   # atualiza as folhas com todas as cartas
```

O comando `final` pula as cartas que já existem. Num computador com 4 núcleos, sem placa de vídeo, cada carta leva de 20 a 50 segundos.

O número da carta aqui vai de 0 a 249. No jogo ela aparece como "Carta 1" a "Carta 250".

## Arquivos

- `gerar.py`: comandos de prévia e de imagem final.
- `cenas_*.py`: as 250 cenas, em ordem. Cada uma começa com `@cena(número)` e um comentário com a ideia dela.
- `nucleo.py`: formas básicas, materiais, câmera, luz e a chamada do Blender.
- `gente.py`, `bichos.py`, `objetos.py`, `cenario.py`: os modelos.
- `pintura.py`: névoa, brilho, cores e pinceladas.
- `folha.py`: mostra modelos soltos, para conferir.
- `MEDIDAS.txt`: tamanho de cada modelo (uma pessoa tem 1 de altura).

Se o desenho de uma carta mudar, aumente o número `ARTE` no `index.html`: a sala de espera avisa quem ainda está com a página antiga aberta.
