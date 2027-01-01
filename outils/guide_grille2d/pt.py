"""Guide « La grille aimantée (2D) » (YopNext), langue : pt. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "A grade magnética em 2D no YopNext"
MENU = "A grade magnética (2D)"
SOUS_TITRE = "Guia · com capturas"
DESCRIPTION = "Mostre uma grade na sua cena 2D no YopNext: plataformas, armadilhas e cenários colam nas casas, borda com borda, sem buraco. Tamanho, cor e início ajustáveis."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 310."
PIED = "YopNext · A grade magnética (2D)"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Em uma cena 2D, a grade magnética ajuda a colocar os objetos retos e borda com borda: plataformas, pisos, armadilhas, caixas. Durante o jogo, ela nunca aparece."),

 ('h2', "Ligar a grade", 'allumer'),
 ('img', 'grille2d_1.jpg', "A grade ligada, com sua janela: o botão da grade está azul"),
 ('ol', [
  "Abra uma cena 2D e toque no botão da grade, em cima, ao lado de **{N:Déplacer}**. Ele fica azul e a janela se abre.",
  "Toque em um objeto para escolhê-lo. A janela diz quantas casas ele ocupa.",
  "Arraste-o: ele cola na casa mais próxima.",
 ]),
 ('tip', "Ligar a grade não move nada. A cruz fecha a janela, mas a grade continua ligada: toque no botão da grade para ver a janela de novo, e mais uma vez para desligar."),

 ('h2', "Colocar, duplicar, aumentar", 'poser'),
 ('ul', [
  "**Arrastar**: o lugar onde o objeto vai ficar aparece em azul. A parte de baixo sempre fica em uma linha: uma caixa pequena toca mesmo o chão.",
  "**{N:Dupliquer}**: a cópia fica logo ao lado, no primeiro lugar livre.",
  "**Puxar uma alça**: a borda para em uma linha, a do lado oposto não se move.",
  "**Adicionar um objeto**: ele já chega dentro de uma casa.",
 ]),
 ('img', 'grille2d_2.jpg', "Durante o gesto, a casa fica azul"),
 ('img', 'grille2d_3.jpg', "Uma plataforma duplicada duas vezes: nenhum buraco"),

 ('h2', "Escolher o tamanho das casas", 'taille'),
 ('ul', [
  "**−** e **+**, ou escreva um número em **{N:Cases (px)}**. 100 pixels são 1 metro: a tela do jogo tem então 16 × 9 casas.",
  "**{N:Comme l'objet}**: as casas ficam do tamanho do objeto escolhido.",
  "**{N:Coller l'objet}**: põe o objeto escolhido na casa mais próxima. Prático para uma fase já começada.",
  "**{N:Voir}** e **{N:Aimanter}** são separados: você pode ver a grade sem que os objetos colem nela.",
 ]),
 ('tip', "Para preencher uma fase inteira com o dedo, leia [Pintar um cenário (2D)](guide:pinceau-2d)."),

 ('h2', "Os outros ajustes", 'reglages'),
 ('img', 'grille2d_4.jpg', "Toque em {N:Plus...} para ver tudo"),
 ('ul', [
  "**{N:Cases carrées}**: desligue para escolher a largura e a altura separadamente.",
  "**{N:Couleur}**, **{N:Visibilité}** e **{N:Épaisseur}**: para ver bem a grade sobre o seu cenário.",
  "**{N:Devant les objets}** ou **{N:Derrière les objets}**: onde a grade é desenhada.",
  "**{N:Au centre}**: uma casa no meio da cena, como as casas do nó **{N:Placer sur la case}**. **{N:À l'objet}**: a grade começa no objeto escolhido.",
  "**{N:Le dessin}**: o vazio em volta de uma imagem não conta. **{N:Toute l'image}**: ele conta.",
 ]),

 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O objeto passa da casa**: seu tamanho não é um número inteiro de casas. Puxe uma alça ou toque em **{N:Comme l'objet}**.",
  "**Fica um buraco entre duas imagens**: em **{N:Plus...}**, escolha **{N:Le dessin}**.",
  "**Só um lado encaixa quando aumento**: o objeto mantém as proporções. Desligue a corrente ao lado de **{N:Largeur, hauteur}**.",
  "**As alças não colam**: o objeto está girado na diagonal.",
 ]),
 ('p', "Em 3D, a grade também tem andares, pincel e retângulo: leia [Construir com a grade (3D)](guide:grille)."),
]
