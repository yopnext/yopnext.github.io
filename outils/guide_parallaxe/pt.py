"""Guide « Un décor en parallaxe » (YopNext), langue pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "Um cenário em paralaxe"
MENU = "Cenário em paralaxe"
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = "Dar profundidade a um cenário 2D no YopNext: as montanhas ficam desfocadas e se movem devagar, o chão passa rápido. Dois controles, nenhum nó."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 303."
PIED = "YopNext · Cenário em paralaxe"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Olhe pela janela de um trem: as árvores passam rápido, as montanhas quase não se mexem. Um cenário em **paralaxe** faz o mesmo, e seu jogo 2D ganha profundidade na hora. Um pouco de desfoque no que está longe reforça o efeito."),
 ('img', 'parallaxe_1.jpg', "O mesmo cenário durante o jogo: montanhas e folhas desfocadas, o herói nítido"),
 ('h2', "1. Preparar as imagens", 'images'),
 ('ol', [
  "É preciso uma imagem por camada: céu, montanhas, colinas, chão... Fora o céu, o fundo da imagem deve ser transparente.",
  "Coloque-as na cena e ordene com **Z**: o maior número fica na frente.",
  "Use imagens mais largas que a tela, ou coloque duas cópias lado a lado.",
 ]),
 ('h2', "2. Ajustar cada camada", 'regler'),
 ('p', "Toque em uma imagem e abra **{N:Réglages}**, parte **{N:Apparence}**. Abaixo da opacidade há dois controles:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = imagem nítida, 60 = muito desfocada. O resultado aparece na hora na cena.",
  "**{N:Défilement : %1 %}**: 0 = a imagem passa como o chão, 100 = ela fica parada na tela, como um céu. Isso aparece durante o jogo.",
 ]),
 ('img', 'parallaxe_2.jpg', "As montanhas estão escolhidas: desfoque 8, deslocação 85"),
 ('h2', "Valores para começar", 'valeurs'),
 ('table', ["Camada", "Desfoque", "Deslocação"], [
  ["Céu", '0', '100'],
  ["Montanhas", '8', '85'],
  ["Colinas", '4', '60'],
  ["Árvores", '2', '30'],
  ["Chão e herói", '0', '0'],
  ["Folhas bem na frente", '12', '0'],
 ]),
 ('tip', "Quanto mais longe, maiores os dois números. Depois, ajuste no olho."),
 ('h2', "3. Fazer a câmera se mover", 'camera'),
 ('p', "Se a câmera não se move, nada passa. Abra **{N:Réglages de la scène...}**, aba **{N:Caméra}**, e escolha seu herói em **{N:Suivre l'objet}**. Toque em **{N:▶  Jouer}** e avance."),
 ('h2', "Mudar o desfoque durante o jogo", 'noeuds'),
 ('p', "Os controles dão os valores de início. Durante o jogo, o nó **{N:Flou de l'objet}** muda o desfoque e o nó **{N:Défilement du décor}** muda a deslocação. Quando você para o jogo, seus ajustes voltam."),
 ('tip', "Uma nuvem pode passar e avançar sozinha: dê a ela o jeito de se mover **{N:Patrouille}** com gravidade 0."),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**Não vejo os controles**: eles aparecem para uma imagem em 2D, não para uma forma, um texto, um botão ou um objeto 3D.",
  "**Falta a deslocação**: desmarque **{N:Fixé à l'écran}**.",
  "**Nada passa**: a câmera não se move, veja o passo 3.",
  "**Dá para ver a borda de uma imagem**: use uma imagem mais larga ou adicione uma cópia ao lado.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "O exemplo “Teste de paralaxe”, em **{N:Exemples}**, contém este cenário. Os outros ajustes estão em [Os ajustes de um objeto](guide:objet) e [Os ajustes da cena](guide:scene)."),
]
