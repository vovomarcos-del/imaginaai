# imaginaAI

Jogo online de cartas e pistas para 3 a 8 pessoas. A cada rodada, um narrador escolhe uma carta ilustrada e dá uma pista; os outros jogadores colocam na mesa cartas da própria mão que combinem com ela, e todos votam tentando descobrir qual era a carta do narrador.

O jogo é a página `index.html` (regras e interface) mais a pasta `cartas/`, com as 250 cartas. As cartas são ilustrações originais: cada uma é uma cena montada em 3D por código, com luz calculada e acabamento de pintura. O código que desenha as cartas está em `arte/`.

## Como funciona

- **Salas:** quem cria a sala recebe um código de 4 letras, um QR code e um link. Os amigos entram com qualquer um dos três.
- **Sala de espera:** cada jogador escolhe um apelido e uma cor (8 cores, sem repetir).
- **Partida:** há um ranking na lateral direita (no celular, em cima do jogo), com a linha de cada jogador destacada para ele, e um placar até 30 pontos.
- **Multijogador:** funciona de três jeitos, com o mesmo `index.html`, escolhidos sozinhos:
  - **Conexão direta entre aparelhos (GitHub Pages):** como no Impostor de Bolso. Não há servidor do jogo: o aparelho de quem cria a sala guarda a partida e conversa direto com os outros por WebRTC, usando a biblioteca [PeerJS](https://peerjs.com) (já embutida no arquivo). O PeerJS usa o servidor público gratuito dele só para os aparelhos se encontrarem. É o modo usado quando a página é aberta no GitHub Pages ou direto do arquivo (com a pasta `cartas/` ao lado).
  - **Servidor próprio (`server.js`):** quando a página é aberta pelo `server.js` (no seu computador ou no Render).
  - **claude.ai:** aberto como artifact no claude.ai, usa o banco de dados de artifacts (capability `db`), como antes. A cópia que está lá é antiga e não tem as cartas novas.

## Chat de voz e de texto

Na sala de espera, quem criou a sala escolhe **Sem chat**, **Chat de voz**, **Chat de texto** ou **Voz e texto** (padrão). Os botões ficam no canto de baixo da tela, na sala de espera e durante a partida.

- **Sem chat:** para jogar todos no mesmo lugar. Não há nada para escrever: o narrador fala a pista em voz alta e só manda a carta.
- **Texto:** cada mensagem tem até 200 letras, e a sala guarda as últimas 30 de cada pessoa. Quem está assistindo também pode escrever.
- **Voz:** só para jogadores da partida. Cada um toca em **Entrar na voz** e libera o microfone; dá para silenciar ou sair quando quiser. Quem não liberar o microfone entra só para ouvir. O som vai direto de um aparelho para o outro (WebRTC, com o PeerJS) e o jogo não grava nada.
- O microfone só funciona em endereço `https://` (como o do GitHub Pages) ou em `localhost`. Em algumas redes a voz pode não conectar, pelo mesmo motivo da conexão direta explicado abaixo.
- No modo servidor próprio, a voz também usa o servidor público do PeerJS para os aparelhos se encontrarem. No claude.ai só há chat de texto.

## Jogar pelo GitHub Pages (conexão direta)

1. No GitHub, abra o repositório e vá em **Settings > Pages**.
2. Em **Build and deployment**, escolha **Deploy from a branch**, a branch **main** e a pasta **/ (root)**, e clique em **Save**.
3. Em alguns minutos o jogo fica em `https://vovomarcos-del.github.io/imaginaai/`.

Cuidados nesse modo:

- **Quem cria a sala precisa deixar a página aberta** até o fim da partida. Se a tela do celular apagar ou a página for fechada, os outros perdem a conexão. Ao abrir de novo o mesmo link no mesmo aparelho, a sala volta de onde parou (ela fica salva no navegador) e os outros se reconectam sozinhos.
- Em algumas redes (por exemplo, certas redes de empresa ou de celular) a conexão direta pode não funcionar. O PeerJS tenta um servidor de retransmissão gratuito nesses casos, mas não há garantia.

## Rodar com o servidor próprio

Precisa só do [Node.js](https://nodejs.org) 18 ou mais novo. Não há dependências para instalar.

```
npm start
```

Depois abra `http://localhost:3000`. O servidor entrega a página e guarda as salas. Os jogadores na mesma rede podem entrar pelo endereço do computador (por exemplo `http://192.168.0.10:3000`). Para jogar com amigos pela internet, o `server.js` precisa rodar num serviço de hospedagem que aceite Node.js.

Configurações opcionais (variáveis de ambiente):

| Variável | Padrão | Para que serve |
|---|---|---|
| `PORT` | `3000` | Porta do servidor. |
| `DATA_FILE` | `data/salas.json` | Arquivo onde as salas são salvas, para sobreviver a um reinício. |
| `ALLOW_ORIGIN` | vazio | Endereços de onde a página pode usar o servidor, separados por vírgula. Só é preciso quando a página fica num endereço e o servidor em outro (ex.: página no GitHub Pages). |
| `MAX_ROOMS` | `500` | Máximo de salas guardadas ao mesmo tempo. |
| `ROOM_TTL_H` | `48` | Horas sem movimento até uma sala ser apagada. |

### Hospedar no Render (plano grátis)

O repositório já tem um `render.yaml` pronto.

1. Crie uma conta em [render.com](https://render.com) entrando com o GitHub.
2. No painel, clique em **New** e depois em **Blueprint**.
3. Dê acesso ao repositório `imaginaai` e escolha-o. O Render lê o `render.yaml` e cria o serviço `imaginaai` no plano grátis.
4. Quando terminar, o jogo fica em um endereço do tipo `https://imaginaai-xxxx.onrender.com`. É esse link que você manda para os amigos, e o QR code da sala já usa ele.

Limites do plano grátis, segundo a [documentação do Render](https://render.com/docs/free):

- o serviço "dorme" depois de 15 minutos sem ninguém acessar, e a primeira visita depois disso demora cerca de um minuto para abrir;
- os arquivos não são guardados entre reinícios, então as salas somem quando o serviço dorme ou é atualizado. Durante uma partida, cada jogada é um acesso, mas uma pausa longa (mais de 15 minutos sem ninguém jogar) pode fazer a sala sumir.

### Página no GitHub Pages e servidor em outro lugar

1. Hospede o `server.js` e defina `ALLOW_ORIGIN` com o endereço do GitHub Pages (por exemplo `https://SEU-USUARIO.github.io`).
2. No `index.html`, preencha `<meta name="imagina-api" content="">` com o endereço do servidor (por exemplo `https://meu-servidor.exemplo.com`).
3. Publique o `index.html` e a pasta `cartas/` no GitHub Pages.

O QR code e o link da sala usam o endereço em que a página foi aberta.

### Diferenças em relação ao claude.ai

- Ninguém precisa de conta nem de convite: quem tem o link entra.
- Cada jogador é identificado por um código guardado no navegador. Trocar de navegador ou limpar os dados do site faz o jogo te tratar como outra pessoa.
- Assim como no claude.ai, as mãos dos jogadores ficam no estado da sala, então quem souber usar as ferramentas do navegador consegue ver as cartas dos outros.

## Regras

- Cada jogador recebe 6 cartas (7 se forem 3 jogadores).
- O narrador escolhe uma carta e dá uma pista. Os outros escolhem 1 carta cada (2 cartas com 3 jogadores).
- As cartas são embaralhadas e mostradas na mesa. Todos, menos o narrador, votam. Ninguém pode votar na própria carta.
- **Pontuação:**
  - Se alguns acertaram, mas não todos: o narrador e quem acertou ganham 3 pontos.
  - Se todos ou ninguém acertaram: o narrador ganha 0 e os outros ganham 2.
  - **Bônus, em toda rodada:** cada jogador (menos o narrador) ganha 1 ponto por voto que a sua carta recebeu.
- O jogo acaba no fim da rodada em que alguém chega a 30 pontos.

## Versão no rodapé

Embaixo de todas as telas aparecem, em letra pequena, a versão e a data da atualização. O número conta as atualizações publicadas no `main` (a 9 é a que criou o rodapé, no pull request 9). A cada nova atualização, some 1 e troque a data na linha `<footer class="versao">` do `index.html`.

## Pastas

- `index.html`: o jogo.
- `cartas/`: as 250 cartas em 800x1200 (carta ampliada) e, em `cartas/p/`, em 400x600 (mão e mesa).
- `arte/`: o código que desenha as cartas, com instruções para refazer uma delas. O jogo não precisa dessa pasta para funcionar.
- `server.js`: o servidor próprio (salas, página e cartas), opcional.
- `package.json`: para rodar com `npm start`.
- `render.yaml`: configuração para hospedar no Render.
- `docs/cartas/`: folhas com todas as 250 cartas.
- `docs/celular/`: capturas de tela do jogo no tamanho de um celular.
