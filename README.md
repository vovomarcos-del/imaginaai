# imaginaAI

Jogo online de cartas e pistas para 3 a 8 pessoas. A cada rodada, um narrador escolhe uma carta ilustrada e dá uma pista; os outros jogadores colocam na mesa cartas da própria mão que combinem com ela, e todos votam tentando descobrir qual era a carta do narrador.

O jogo inteiro está em um único arquivo, `index.html`: regras, interface e as 250 cartas, que são ilustrações originais desenhadas em SVG por código.

## Como funciona

- **Salas:** quem cria a sala recebe um código de 4 letras, um QR code e um link. Os amigos entram com qualquer um dos três.
- **Sala de espera:** cada jogador escolhe um apelido e uma cor (8 cores, sem repetir).
- **Partida:** há um ranking na lateral esquerda, com a linha de cada jogador destacada para ele, e um placar até 30 pontos.
- **Multijogador:** o estado do jogo fica no banco de dados de artifacts do claude.ai (capability `db`). Por isso, o arquivo só funciona online quando aberto como artifact no claude.ai, e cada jogador precisa ter acesso de edição à página.

## Regras

- Cada jogador recebe 6 cartas (7 se forem 3 jogadores).
- O narrador escolhe uma carta e dá uma pista. Os outros escolhem 1 carta cada (2 cartas com 3 jogadores).
- As cartas são embaralhadas e mostradas na mesa. Todos, menos o narrador, votam. Ninguém pode votar na própria carta.
- **Pontuação:**
  - Se alguns acertaram, mas não todos: o narrador e quem acertou ganham 3 pontos.
  - Se todos ou ninguém acertaram: o narrador ganha 0 e os outros ganham 2.
  - **Bônus, em toda rodada:** cada jogador (menos o narrador) ganha 1 ponto por voto que a sua carta recebeu.
- O jogo acaba no fim da rodada em que alguém chega a 30 pontos.

## Pastas

- `index.html`: o jogo.
- `docs/cartas/`: folhas com todas as 250 cartas.
- `docs/celular/`: capturas de tela do jogo no tamanho de um celular.
