"""Guide « Peindre un décor (2D) » (YopNext), langue : pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "Pintar um cenário em 2D no YopNext: pincel, retângulo e borracha"
MENU = "Pintar um cenário (2D)"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Pinte com o dedo o cenário do seu jogo 2D no YopNext: pincel, retângulo e borracha, casa por casa. Cada imagem pode ser um simples cenário, um chão sólido ou um objeto para coletar."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 314."
PIED = "YopNext · Pintar um cenário (2D)"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Em vez de colocar as imagens uma a uma, você as pinta com o dedo: um chão, um muro ou uma fila de moedas em um só gesto. E escolhe o que o herói pode atravessar ou não."),

 ('h2', "Abrir o pincel", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "A barra embaixo: as ferramentas e depois as suas imagens"),
 ('ol', [
  "Em uma cena 2D, toque em **{N:+ Ajouter...}**, depois em **{N:Outils}**, **{N:Pinceau de décor}** e **{N:Ajouter}**.",
  "A grade acende e uma barra se abre na parte de baixo da tela.",
  "Toque em uma imagem. Para adicionar uma nova, toque na primeira casa da barra.",
 ]),
 ('tip', "Outro caminho: a janela da grade tem um botão **{N:Peindre avec cette grille...}**. Para escolher o tamanho das casas, leia [A grade magnética (2D)](guide:grille-2d)."),

 ('h2', "Pintar, preencher, apagar", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "O muro de pedra é desenhado durante o gesto, com o tamanho em casas"),
 ('ul', [
  "**{N:Pinceau}**: toque em uma casa, ou deslize o dedo para preencher várias.",
  "**{N:Rectangle}**: deslize de um canto ao outro, todo o interior é preenchido.",
  "**{N:Gomme}**: deslize sobre o que está pintado para tirar. O que você colocou de outro jeito não corre risco.",
  "**−** e **+**: uma imagem grande, como uma árvore, pode ocupar várias casas.",
 ]),
 ('tip', "Deslize com dois dedos para mover a vista, e toque em ↶ para desfazer o último gesto."),

 ('h2', "Cenário, sólido ou objeto?", 'choix'),
 ('p', "Antes de pintar, escolha o que a imagem vai fazer:"),
 ('ul', [
  "**{N:Décor}**: o herói passa na frente, nada o bloqueia. Para uma árvore, um arbusto, uma flor.",
  "**{N:Solide}**: o herói anda em cima e bate nele. Para um chão ou um muro.",
  "**{N:Objet}**: cada casa vira um objeto de verdade, para uma moeda a coletar ou um inimigo. Ajuste bem o primeiro (a tag, o comportamento): os seguintes são cópias dele.",
 ]),
 ('p', "Com a barra aberta, o que é sólido tem um contorno laranja e os objetos, um roxo. Essas cores nunca aparecem durante o jogo. Cada imagem guarda a sua escolha."),

 ('h2', "Mudar o que já está pintado", 'changer'),
 ('img', 'pinceau2d_3.jpg', "O primeiro tijolo virou cenário, os outros dois continuam sólidos"),
 ('ol', [
  "Toque na imagem na barra, depois em **{N:Décor}**, **{N:Solide}** ou **{N:Objet}**. Nada muda ainda na cena.",
  "Passe o dedo nas peças que quer mudar: só elas mudam.",
  "Ou toque em **{N:Tout changer (%1)}**: todas as peças dessa imagem mudam. O número diz quantas.",
 ]),
 ('tip', "Olhe o contorno laranja: se ele sumir, o herói agora pode atravessar a peça."),

 ('h2', "Tirar a barra do caminho", 'bandeau'),
 ('ul', [
  "**As duas setas**: a barra passa para cima ou para baixo da tela.",
  "**O triângulo**: ela se recolhe, para ver melhor a cena.",
  "**A cruz**: ela fecha. Para continuar mais tarde, toque no seu **{N:Décor peint}** na cena, depois em **{N:Peindre...}** nos ajustes dele.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O herói atravessa o chão**: ele não tem contorno laranja. Escolha a imagem dele, toque em **{N:Solide}**, depois em **{N:Tout changer (%1)}**.",
  "**O herói bate em uma árvore**: é o contrário, escolha **{N:Décor}** para essa árvore.",
  "**O dedo move a vista em vez de pintar**: nenhuma ferramenta está ligada. Toque em **{N:Pinceau}**.",
  "**Não consigo coletar uma moeda**: ela está pintada como cenário. Escolha **{N:Objet}**, depois use o nó **{N:Quand se touchent}**.",
 ]),
 ('p', "Em 3D, a grade tem o seu próprio pincel: leia [Construir com a grade (3D)](guide:grille)."),
]
