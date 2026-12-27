# Kids Channel — desenho o dia todo

Uma TV de desenhos no navegador: os canais oficiais infantis do YouTube que ficam
ao vivo 24 horas, organizados numa grade numerada igual à TV da sala. É só escolher e apertar o play.

**No ar:** https://kids-channel.vercel.app

## Como funciona

- Cada canal é a live oficial do próprio desenho no YouTube, tocando embutida
  na página (`youtube-nocookie.com/embed/live_stream?channel=...`).
- Canal com live específica de um desenho dentro de um canal maior (Jovens Titãs
  no Cartoon Network, Picolino no Pica-Pau, Pokémon em português) entra pelo
  vídeo daquela live; se ela acabar, o player cai pra live atual do canal.
- Canal sem live no momento aparece como "dormindo", com botão pra ir pra
  um canal ao vivo. Se ele voltar ao vivo, o site pega sozinho.
- Favoritos e último canal ficam guardados no aparelho. Sem cadastro.

## Grade (conferida em 27/12/2026)

| Canal | Desenho | Canal no YouTube | Ao vivo na conferência |
|---|---|---|---|
| 1 | Os Jovens Titãs em Ação | Cartoon Network Brasil | sim |
| 2 | Ben 10 | Ben 10 Brasil | sim |
| 3 | Ursos sem Curso | Ursos sem Curso | nsim |
| 4 | Hora de Aventura | Hora de Aventura Brasil | sim |
| 5 | Clarêncio, o Otimista | Clarêncio Brasil | sim |
| 6 | As Meninas Superpoderosas | As Meninas Superpoderosas | sim |
| 7 | Steven Universo | Steven Universo Brasil | sim |
| 8 | O Incrível Mundo de Gumball | O Incrível Mundo de Gumball | sim |
| 9 | Pica-Pau | Pica-Pau em Português | sim |
| 10 | Picolino | Pica-Pau em Português | sim |
| 11 | Bluey | Bluey Português Brasil | sim |
| 12 | Miraculous Ladybug | Miraculous, As Aventuras de Ladybug | nsim |
| 13 | Masha e o Urso | TaDaBoom Português | sim |
| 14 | Discovery Kids | Discovery Kids Brasil | nsim |
| 15 | Talking Tom | Talking Tom & Friends Brasil | sim |
| 16 | Pokémon (em português) | Pokémon TV oficial | sim |
| 17 | Adult Swim | Adult Swim Brasil | nsim |
| 18 | Om Nom | Super Toons TV | sim |
| 19 | Booba | Super Toons TV | sim |
| 20 | Leo e Tig | Super Toons TV | sim |
| 21 | Grizzy e os Lemmings | WildBrain Crianças | sim |
| 22 | Garfield | WildBrain Crianças | sim |
| 23 | Ben e Holly | Ben e Holly em Português | sim |
| 24 | Peppa Pig | Peppa Pig em Português | sim |
| 25 | PJ Masks | PJ Masks em Português | sim |
| 26 | Luluzinha | Luluzinha, WildBrain | sim |
| 27 | 44 Gatos | 44 Gatos em Português | sim |
| 28 | Nick Jr. | Nick Jr. em Português | sim |
| 29 | Pocoyo | Pocoyo Português Brasil | sim |
| 30 | Léo, o Caminhão |  | sim |
| 31 | Bob Esponja |  | sim |
| 32 | Larva |  | sim |
| 33 | Sunny Bunnies |  | sim |
| 34 | Morphle |  | sim |
| 35 | Oggy e as Baratas |  | sim |
| 36 | Oddbods |  | sim |
| 37 | Bebefinn |  | sim |
| 38 | Pinkfong |  | sim |
| 39 | Patrulha Canina |  | sim |
| 40 | Baby Alive |  | sim |
| 41 | LooLoo Kids |  | sim |
| 42 | My Little Pony |  | sim |
| 43 | Little Baby Bum |  | sim |
| 44 | Boris e Rufus |  | sim |
| 45 | Transformers Rescue Bots |  | sim |
| 46 | Octonautas |  | sim |
| 47 | Supa Strikas |  | sim |
| 48 | Looney Tunes |  | sim |
| 49 | Tom e Jerry |  | sim |
| 50 | ARPO, o Robô |  | sim |
| 51 | Simon's Cat |  | sim |
| 52 | Angry Birds |  | sim |
| 53 | Popeye |  | sim |
| 54 | Peppa Pig Músicas |  | sim |

O canal do Pokémon tem três lives ao mesmo tempo, uma por idioma
(português, inglês e espanhol). A grade sempre aponta pra live em português.

## Estrutura

- `site/` — o site em si (HTML, CSS e JS num arquivo só, sem build).
  É a pasta raiz do projeto na Vercel.
- `ferramentas/` — scripts de conferência dos canais na YouTube Data API
  (nome, avatar, live atual, idioma e se permite embed) e os dados coletados.

## Publicação

Push na branch `main` deste repositório publica automaticamente na Vercel
(projeto `kids-channel`, pasta raiz `site`).

Os desenhos, nomes e imagens pertencem aos seus respectivos canais e estúdios.

## Lives temporárias ficam fora da grade

Nem toda live é canal 24h. Live de época (Natal, Halloween, férias) ou de
tema passageiro acaba, e canal da grade apontando pra ela morre junto.
A auditoria em `ferramentas/auditoria_lives.py` mostra há quantos dias cada
live está no ar: live rodando há semanas ou meses é 24h de verdade
(Bluey há quase um ano, Luluzinha há mais de um ano); live temática ou que
começou hoje é temporária. Por isso Peppa de Natal e Peppa no Halloween
não viraram canal: a Peppa entra pelo canal, que sempre resolve a live
atual dela. O mesmo vale pro 44 Gatos, cuja live do momento é uma
maratona de Natal.
