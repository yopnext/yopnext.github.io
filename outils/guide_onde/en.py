TITRE = 'A shockwave in YopNext'
MENU = 'A shockwave'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'In YopNext, a single node sends out a shockwave that bends the picture, in 2D and in 3D: explosion, ship engine, very strong hit. With the example of a ship and its black smoke.'
DEPUIS = 'ℹ️ For YopNext, from version 321.'
PIED = 'YopNext · A shockwave'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'A ring starts from an object, grows and bends the picture behind it, as if the air were twisting. It is perfect for an explosion, a ship engine or a very strong hit. One node is enough, the same in 2D and in 3D.'),
 ('img', 'onde_1.jpg', 'The wave bends the sky around the ship'),

 ('h2', 'Send out a wave', 'noeud'),
 ('ol', [
  'In the nodes, add an event, for example **{N:Au clic sur un objet}**.',
  'Connect it to **{N:Onde de choc}** (in **{N:Particules et effets}**) and choose the object it starts from.',
  'Tap **{N:▶  Jouer}**, then tap the object: the wave starts.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Tapping the ship sends out a strong wave'),
 ('tip', 'There is nothing to place in the scene: the wave starts from the middle of the object. It stays where it was born, even if the object keeps moving.'),

 ('h2', 'The settings', 'reglages'),
 ('ul', [
  '**The strength**: {N:Légère}, {N:Normale}, {N:Forte} or {N:Énorme}.',
  '**{N:Taille (m)}**: how far the ring spreads around the object.',
  '**{N:Secondes}**: how long it takes. Short is a sharp hit; long is a slow wave.',
  '**{N:Bords simples}** or **{N:Bords colorés}**: with colours, the edge shines a little like a rainbow.',
 ]),

 ('h2', 'A ship and its black smoke', 'vaisseau'),
 ('p', 'The smoke is not in this node: it is an effect from the [Particles](guide:particules) tool, attached to the ship.'),
 ('ol', [
  'Tap **{N:Outils}**, then **{N:Particules...}**, and choose the **{N:Fumée}** model.',
  'On the **{N:Apparence}** page, pick almost black colours and raise the **{N:Opacité}**.',
  'On the **{N:Mouvement}** page, turn **{N:Direction}** towards the back of the ship. In 3D, push **{N:Avant / arrière}** all the way to the back instead.',
  'Tap **{N:Enregistrer}**, then **{N:Poser dans la scène}**, and place the smoke at the back of the ship.',
  'Tap the smoke and, in its settings, choose the ship in **{N:Parent}**: it follows it everywhere ([learn more](guide:parents)).',
  'For regular waves, connect **{N:Toutes les}** to **{N:Onde de choc}**, with the ship.',
 ]),
 ('img', 'onde_2.jpg', 'The same effect in 3D: the columns bend as the wave goes by'),

 ('h2', 'If it does not work', 'souci'),
 ('ul', [
  '**You can hardly see anything**: the wave bends what is behind it. On a plain background, there is nothing to bend. Add some scenery: stars, trees, walls.',
  '**No wave in 3D**: it is turned off when **{N:Qualité 3D}** is on **{N:Basse}**, or when **{N:Automatique}** lowered the quality because the device was struggling. This setting is in the [scene settings](guide:scene).',
  '**My buttons bend too**: in 2D, the wave bends the whole picture, buttons included. In 3D, the HUD buttons do not move.',
  '**A wave suddenly disappears**: there are 6 at most at the same time. The oldest one makes room.',
 ]),

 ('h2', 'Going further', 'plus'),
 ('p', 'In **{N:Exemples}**, open “The dark ship”: it shows the wave and the smoke, in 2D and then in 3D.'),
]
