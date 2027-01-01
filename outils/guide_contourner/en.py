TITRE = 'Enemies that go around walls in YopNext'
MENU = 'Enemies that go around walls (2D)'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'In YopNext, an enemy finds its own way to the hero: it goes around walls and through open doors. With a single node, or with no node using a patrol.'
DEPUIS = 'ℹ️ For YopNext, from version 320. The screenshots are in French.'
PIED = 'YopNext · Enemies that go around walls (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'In a dungeon or a maze seen from above, the enemy finds its way by itself. There are no cells or points to place: it looks at your walls.'),
 ('img', 'contourner_1.jpg', 'The red one went around the walls to reach the blue hero. The grey one goes straight: it stays stuck'),

 ('h2', 'With a node', 'noeud'),
 ('ol', [
  'Add your hero and set it to **{N:Personnage vu de dessus}**. Set your walls to **{N:Solide (ne bouge pas)}**.',
  'Add the enemy and set it to **{N:Personnage vu de dessus}** too, with **{N:Commandes}** on **{N:Aucune}**.',
  'In the nodes, connect **{N:Au démarrage}** to **{N:Poursuivre}**: the enemy first, then the hero.',
  'Tap **{N:▶  Jouer}** and hide behind a wall: it walks around it.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Two nodes are enough'),
 ('ul', [
  '**{N:Contourne les murs}** or **{N:Va tout droit}**: a new node goes around. Nothing changes in your older projects: it goes straight until you choose the other one.',
  "**{N:Sans passage : s'approche}**: if everything is closed, it gets as close to the hero as it can.",
  '**{N:Sans passage : attend}**: if everything is closed, it stops. It starts again as soon as a way opens.',
 ]),

 ('h2', 'A guard on patrol, with no node', 'patrouille'),
 ('ol', [
  'Set the guard to **{N:Patrouille}**, then tap **{N:Réglages...}**.',
  'Set **{N:Départ vers}** to **{N:Haut}** or **{N:Bas}**: it can then move in every direction.',
  'Type a distance in **{N:Poursuit le héros (m)}**, for example `5`.',
  "Two settings appear: **{N:Devant un mur}** (choose **{N:Contourne}**) and **{N:Sans passage}** ({N:S'approche} or {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'The patrol and its two settings: {N:Devant un mur} and {N:Sans passage}'),
 ('p', 'When the hero is too far away, the guard goes back to its place, around the walls, and starts its patrol again.'),

 ('h2', 'What counts as a wall', 'murs'),
 ('ul', [
  'Objects set to **{N:Solide (ne bouge pas)}**, solid scenery painted with the brush, and [zones with several points](guide:zone-points) that block.',
  'Not a wall: **{N:Décor (traversable)}**, and an object where **{N:Capteur (détecte, sans choc)}** is ticked.',
  'A crate set to **{N:Tombe (gravité)}** is not a wall either: the enemy pushes it.',
  'The enemy takes its own size into account: a big monster does not fit through a small gap.',
 ]),
 ('tip', 'A door that opens or closes during the game changes its route: it looks for a new one by itself.'),

 ('h2', 'If it does not work', 'souci'),
 ('ul', [
  '**It stays stuck against the wall**: check that the node is on **{N:Contourne les murs}**.',
  '**It does not move**: the way may be too narrow for it. Make the enemy smaller or the corridor wider.',
  '**It walks through walls**: your walls are on **{N:Décor (traversable)}**. Set them to **{N:Solide (ne bouge pas)}**.',
  '**I cannot see {N:Devant un mur}**: you need **{N:Départ vers}** on **{N:Haut}** or **{N:Bas}**, and a distance in **{N:Poursuit le héros (m)}**.',
  '**My game is seen from the side, or in 3D**: there, the enemy always goes straight.',
  '**My enemies walk over each other**: they go around walls, but they do not avoid each other.',
 ]),

 ('h2', 'Going further', 'plus'),
 ('p', 'In **{N:Exemples}**, open “The dungeon guards” and close the door to see them change their route. Also read [Behaviour](guide:comportement#patrouille) and [Painting scenery](guide:pinceau-2d).'),
]
