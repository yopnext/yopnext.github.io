TITRE = 'Monter dans un véhicule et en descendre dans YopNext'
MENU = 'Monter dans un véhicule (3D)'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = 'Ton personnage marche, monte dans une voiture ou sur une moto volante, conduit, puis redescend, dans YopNext : la case à cocher, le conducteur visible, les boutons et les nœuds.'
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 319. Les captures sont en français.'
PIED = 'YopNext · Monter dans un véhicule (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Sans aucun nœud', 'simple'),
 ('ol', [
  'Dans une scène 3D, touche **{N:+ Ajouter...}** et pose un **{N:Chevalier animé}**, puis une **{N:Voiture}** ou une **{N:Moto volante}**.',
  'Choisis le véhicule. Dans **{N:Réglages}**, partie **{N:Comportement}**, touche **{N:Réglages...}**.',
  'Coche **{N:On peut monter dedans}**.',
  'Touche **{N:▶  Jouer}**. Approche ton personnage du véhicule : le bouton **{N:Monter (véhicule)|Monter}** apparaît. Au volant, il devient **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'À côté du camion : le bouton {N:Monter (véhicule)|Monter} apparaît'),
 ('p', "Les boutons et la caméra passent tout seuls du personnage au véhicule. Tant que personne n'est dedans, il attend, garé, moteur coupé. Sur PC : la touche E."),

 ('h2', 'Voir le conducteur', 'conducteur'),
 ('p', 'Le réglage **{N:Conducteur}** propose **{N:Caché}** (le personnage disparaît dans le véhicule) ou **{N:Visible}** (on le voit assis dessus, pour une moto ou un kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur} : {N:Visible}. Le chevalier est assis sur la moto'),
 ('ul', [
  '**{N:Hauteur siège (m)}** : monte ou descend le personnage sur son siège.',
  "**{N:Siège avant (m)}** : l'avance, ou le recule avec un nombre négatif.",
 ]),
 ('tip', "Ton personnage s'assied si son modèle 3D a une animation dont le nom commence par `Sit`. Le chevalier fourni en a une. Sinon, il reste debout."),

 ('h2', 'Ton propre bouton', 'bouton'),
 ('p', "Dans ta scène HUD, ajoute un **{N:Bouton d'action}** et choisis **{N:Monter / descendre (véhicule)|Monter / descendre}** dans **{N:Ce bouton fait}**. Il remplace le bouton fourni."),
 ('p', 'Tes autres boutons se montrent seulement quand ils servent : les pédales au volant, le saut à pied.'),

 ('h2', 'Avec des nœuds', 'noeuds'),
 ('p', 'Le nœud **{N:Quand on monte / descend (3D)}** lance ce que tu veux à ce moment-là : un message, un bruit, une musique.'),
 ('img', 'monter/{langue}/monte.png', 'Un message quand le personnage monte dans la voiture'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}** : choisis le véhicule, puis **{N:On monte}** ou **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}** : fait monter ou descendre un personnage. **{N:L'un ou l'autre}** : il descend s'il est dedans, sinon il monte.",
  "**{N:Si est dans un véhicule (3D)}** : deux sorties, oui et non. Exemple : le garde n'attaque pas un joueur en voiture.",
 ]),
 ('p', "Avec **{N:Monter (de loin)}**, le personnage monte même s'il est à l'autre bout de la scène. Exemple : toucher la voiture pour y monter."),
 ('img', 'monter/{langue}/toucher.png', 'Toucher la voiture suffit pour monter dedans'),

 ('h2', 'Si ça ne marche pas', 'souci'),
 ('ul', [
  '**Pas de bouton** : approche-toi plus près, et vérifie que la case est bien cochée.',
  '**Toujours pas de bouton** : ton personnage doit être réglé sur **{N:Personnage (joystick, saut)}**, et ses **{N:Commandes}** pas sur **{N:Aucune}**.',
  "**La voiture part sans moi** : la case **{N:On peut monter dedans}** n'est pas cochée.",
  "**La moto garde son pilote quand elle est garée** : elle vient d'une version plus ancienne. Supprime son fichier dans **{N:Assets}**, puis ajoute-la de nouveau.",
  "**Rien de tout ça en 2D** : les véhicules n'existent que dans une scène 3D.",
 ]),

 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', 'Dans **{N:Exemples}**, ouvre « Monter dans un véhicule » : un chevalier, un camion et une moto volante. Lis aussi [Faire une voiture](guide:voiture) et [Faire une moto volante](guide:vaisseau).'),
]
