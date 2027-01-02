TITRE = 'Uma onda de choque no YopNext'
MENU = 'Uma onda de choque'
SOUS_TITRE = 'Guia · com capturas'
DESCRIPTION = 'No YopNext, um único nó lança uma onda de choque que dobra a imagem, em 2D e em 3D: explosão, motor de nave, golpe muito forte. Com o exemplo de uma nave e da sua fumaça preta.'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 321.'
PIED = 'YopNext · Uma onda de choque'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Um anel sai de um objeto, cresce e dobra a imagem atrás dele, como se o ar se torcesse. É perfeito para uma explosão, o motor de uma nave ou um golpe muito forte. Basta um nó, o mesmo em 2D e em 3D.'),
 ('img', 'onde_1.jpg', 'A onda dobra o céu em volta da nave'),

 ('h2', 'Lançar uma onda', 'noeud'),
 ('ol', [
  'Nos nós, adicione um evento, por exemplo **{N:Au clic sur un objet}**.',
  'Ligue-o a **{N:Onde de choc}** (em **{N:Particules et effets}**) e escolha o objeto de onde ela sai.',
  'Toque em **{N:▶  Jouer}** e depois no objeto: a onda sai.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Tocar na nave lança uma onda forte'),
 ('tip', 'Você não precisa pôr nada na cena: a onda sai do meio do objeto. Ela fica onde nasceu, mesmo que o objeto siga o seu caminho.'),

 ('h2', 'As configurações', 'reglages'),
 ('ul', [
  '**A força**: {N:Légère}, {N:Normale}, {N:Forte} ou {N:Énorme}.',
  '**{N:Taille (m)}**: até onde o anel se espalha em volta do objeto.',
  '**{N:Secondes}**: o tempo que ele leva. Curto é um golpe seco; longo é uma onda lenta.',
  '**{N:Bords simples}** ou **{N:Bords colorés}**: com cores, a borda brilha um pouco como um arco-íris.',
 ]),

 ('h2', 'Uma nave e a sua fumaça preta', 'vaisseau'),
 ('p', 'A fumaça não está neste nó: é um efeito da ferramenta [Partículas](guide:particules), preso à nave.'),
 ('ol', [
  'Toque em **{N:Outils}**, depois em **{N:Particules...}**, e escolha o modelo **{N:Fumée}**.',
  'Na página **{N:Apparence}**, ponha cores quase pretas e aumente a **{N:Opacité}**.',
  'Na página **{N:Mouvement}**, vire **{N:Direction}** para a traseira da nave. Em 3D, leve **{N:Avant / arrière}** todo para trás.',
  'Toque em **{N:Enregistrer}**, depois em **{N:Poser dans la scène}**, e coloque a fumaça na traseira da nave.',
  'Toque na fumaça e, nas configurações dela, escolha a nave em **{N:Parent}**: ela a segue por toda parte ([saiba mais](guide:parents)).',
  'Para ondas regulares, ligue **{N:Toutes les}** a **{N:Onde de choc}**, com a nave.',
 ]),
 ('img', 'onde_2.jpg', 'O mesmo efeito em 3D: as colunas se dobram quando a onda passa'),

 ('h2', 'Se não funcionar', 'souci'),
 ('ul', [
  '**Quase não se vê nada**: a onda dobra o que está atrás dela. Num fundo liso, não há nada para dobrar. Adicione um cenário: estrelas, árvores, paredes.',
  '**Sem onda em 3D**: ela fica desligada quando **{N:Qualité 3D}** está em **{N:Basse}**, ou quando **{N:Automatique}** baixou a qualidade porque o aparelho estava com dificuldade. Essa opção fica nas [configurações da cena](guide:scene).',
  '**Os meus botões também se dobram**: em 2D, a onda dobra a imagem toda, botões incluídos. Em 3D, os botões do HUD não se mexem.',
  '**Uma onda some de repente**: há no máximo 6 ao mesmo tempo. A mais antiga dá lugar.',
 ]),

 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Em **{N:Exemples}**, abra “A nave sombria”: ela mostra a onda e a fumaça, em 2D e depois em 3D.'),
]
