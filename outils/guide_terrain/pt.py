"""Guide « terrain » (YopNext), langue : pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "Criar uma paisagem 3D no YopNext"
MENU = "Terreno 3D"
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = "Montanhas, rios, florestas: esculpir, pintar e plantar uma paisagem 3D com o dedo no YopNext, e depois andar nela no jogo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 304. As capturas estão em francês."
PIED = "YopNext · Terreno 3D"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Com esta ferramenta, você faz o chão do seu jogo 3D com o dedo: montanhas, vales, caminhos, florestas, lagos. Também dá para partir de uma paisagem pronta e retocar."),
 ('h2', "Sua primeira paisagem em 1 minuto", 'ouvrir'),
 ('ol', [
  "Abra uma cena 3D e depois **{N:Outils}** → **{N:Terrain 3D...}**.",
  "Na aba **{N:Relief}**, escolha um modelo na lista de **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** ou **{N:Falaises}**.",
  "Toque em **{N:Créer}**. A paisagem aparece, já colorida.",
 ]),
 ('img', 'terrain_1.jpg', "A aba {N:Relief}, com o modelo {N:Montagnes}"),
 ('tip', "Um dedo pinta, dois dedos movem a vista. O botão **{N:Vue}** permite girar com um dedo só, **{N:Dessus}** mostra tudo de cima. **↶** desfaz o último traço."),
 ('h2', "Esculpir o chão", 'relief'),
 ('p', "Escolha uma ferramenta e deslize o dedo no chão. Quanto mais você insiste, mais ela age:"),
 ('ul', [
  "**{N:Monter}** e **{N:Creuser}**: uma colina, um buraco. Os seis círculos amarelos mudam a forma do pincel.",
  "**{N:Aplatir}**: um lugar plano, para colocar uma casa ou uma estrada.",
  "**{N:Lisser}**: suaviza as encostas íngremes demais.",
  "**{N:Bosses}**: um chão irregular, mais natural.",
  "**{N:Paliers}**: grandes degraus.",
  "**{N:Taille}** e **{N:Force}**: a largura do pincel e a força dele.",
 ]),
 ('p', "**{N:Plat}** deixa tudo plano, **{N:Tout lisser}** suaviza a paisagem inteira. **{N:Image → relief}** faz o relevo com uma imagem cinza do seu projeto: preto = embaixo, branco = em cima."),
 ('tip', "Os objetos colocados no chão sobem e descem com ele."),
 ('h2', "Pintar o chão", 'peinture'),
 ('img', 'terrain_2.jpg', "A aba {N:Peinture}: um caminho de terra pintado com o dedo"),
 ('p', "Você tem quatro camadas. Toque em uma camada, escolha a imagem dela embaixo (grama, terra, rocha, areia, neve...) e pinte."),
 ('ul', [
  "**{N:Couleurs automatiques}**: o YopNext pinta sozinho conforme a altura e a inclinação. Assim que você pinta à mão, a caixa é desmarcada.",
  "**{N:Remplir}**: põe a camada escolhida em tudo.",
  "**Suas próprias imagens**: importe em PNG nos Assets, pasta **{N:Images}**. Elas vêm depois das do YopNext, com a seta ▶.",
 ]),
 ('h2', "Plantar árvores e pedras", 'plantes'),
 ('img', 'terrain_3.jpg', "A aba {N:Plantes}: pinheiros, árvores e pedras misturados"),
 ('ol', [
  "Toque no que você quer plantar. Pode escolher vários, o YopNext mistura.",
  "Toque em **{N:Planter}** e deslize o dedo no chão. **{N:Densité}** deixa mais ou menos juntos, **{N:Grandeur}** muda o tamanho.",
  "Para tirar alguns, toque em **{N:Arracher}** e passe de novo por cima.",
 ]),
 ('tip', "Seus modelos 3D importados também estão lá. São no máximo 2 000 plantas. Elas são cenário: o jogador passa através delas e um nó não pode escolhê-las. Para uma árvore que bloqueia, coloque um objeto de verdade."),
 ('h2', "Adicionar água", 'eau'),
 ('img', 'terrain_4.jpg', "A aba {N:Eau}: uma ilha, uma lagoa"),
 ('p', "Marque **{N:Eau}**: ela enche tudo o que está abaixo da altura dela. Para um lago, cave um buraco; para um rio, um sulco comprido."),
 ('ul', [
  "**{N:Hauteur}**: sobe ou desce o nível da água.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: cores prontas. **{N:Autre...}**: a cor que você quiser.",
  "**{N:Opacité}** e **{N:Vagues}**: ver o fundo ou não, e o movimento da água.",
 ]),
 ('h2', "No jogo", 'jeu'),
 ('img', 'terrain_6.jpg', "A paisagem no jogo"),
 ('p', "Feche a ferramenta com o X e toque em **{N:▶  Jouer}**: o terreno já é sólido, não há nada para ajustar."),
 ('ul', [
  "Um **{N:Personnage (joystick, saut)}** anda nas encostas, um objeto **{N:Tombe (gravité)}** rola até embaixo.",
  "Um simples cenário colocado no chão também segue o relevo quando um nó o move.",
  "A água não bloqueia e não afoga. Para reagir quando o jogador entra nela, coloque dentro um {N:Cube} em **{N:Décor (traversable)}**, opacidade 0, e use o nó **{N:Quand se touchent}**.",
 ]),
 ('h2', "Guardar e reutilizar uma paisagem", 'maps'),
 ('img', 'terrain_5.jpg', "A aba {N:Réglages}: nome do mapa, tamanho do terreno e vistas"),
 ('p', "Em **{N:Réglages}**, escreva um nome e toque em **{N:Enregistrer}**: sua paisagem fica nos Assets, pasta **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}**: põe um mapa guardado na cena aberta. É uma cópia: mudar a cena não muda o mapa.",
  "**{N:Taille du terrain}**: 100, 200 ou 300 m de lado. Quanto maior, menos detalhado é o relevo.",
  "**{N:Partager}**, nos Assets: envia seu mapa para alguém, que abre com **{N:Importer...}**.",
 ]),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A ferramenta não abre**: ela precisa de uma cena 3D.",
  "**O jogo está lento**: ponha menos plantas e desmarque **{N:Ombres des plantes}** em **{N:Réglages}**.",
  "**Um objeto está enterrado ou flutua**: escolha-o e mude a posição **Y** (a altura).",
  "**Meu dedo move a vista em vez de pintar**: o botão **{N:Vue}** está ligado, toque nele.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Leia também [Construir com a grade](guide:grille), [Câmera de uma cena 3D](guide:camera-3d) e [Fazer um carro](guide:voiture): ele anda muito bem nas colinas."),
]
