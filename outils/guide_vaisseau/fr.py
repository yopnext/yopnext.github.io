TITRE = 'Faire une moto volante à conduire dans YopNext'
MENU = 'Faire une moto volante (3D)'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = 'Une moto volante ou un vaisseau 3D qui flotte au-dessus du sol, suit les pentes et se penche dans les virages dans YopNext : commandes, réglages, turbo et nœuds.'
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 318. Les captures sont en français.'
PIED = 'YopNext · Faire une moto volante (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'La moto toute prête', 'prete'),
 ('ol', [
  'Dans une scène 3D, touche **{N:+ Ajouter...}**, puis **{N:Moto volante}**.',
  'Touche **{N:▶  Jouer}**. Elle flotte **sans aucun nœud**, et la caméra la suit.',
 ]),
 ('img', 'vaisseau_1.jpg', 'Le jeu « Motos du désert », à ouvrir dans {N:Exemples}'),

 ('h2', 'Conduire', 'conduire'),
 ('ul', [
  '**{N:Accélérer}** : elle avance. **{N:Freiner}** : elle ralentit, mais ne recule jamais.',
  '**{N:Reculer}** : un bouton à part, pour se dégager.',
  '**<** et **>** : elle tourne et se penche. Si ton doigt glisse à côté du bouton, elle continue de tourner tant que tu ne le lèves pas.',
  'Sur PC : les flèches du clavier.',
 ]),
 ('p', "Elle suit les pentes toute seule et ne se retourne jamais. Une falaise trop raide l'arrête."),

 ('h2', 'Les réglages', 'reglages'),
 ('p', 'Choisis la moto. Dans **{N:Réglages}**, partie **{N:Comportement}**, touche **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'La façon de bouger {N:Vaisseau} et ses réglages'),
 ('ul', [
  '**{N:Hauteur de vol (m)}** : la distance entre le sol et la moto.',
  '**{N:Penche (°)}** : de combien elle se couche dans les virages. 0 = elle reste à plat.',
  "**{N:Vitesse (km/h)}**, **{N:Accélération}** et **{N:Freins}** : plus le nombre est grand, plus elle va vite, démarre fort ou s'arrête court.",
  '**{N:Adhérence (%)}** : plus le nombre est petit, plus elle glisse sur le côté dans les virages.',
 ]),
 ('tip', "Les **{N:Commandes}** sont les mêmes que pour la voiture : boutons, joystick, ou pencher l'appareil. Lis [Faire une voiture](guide:voiture#reglages)."),

 ('h2', 'Avec ton propre modèle 3D', 'modele'),
 ('p', 'Importe ton modèle et pose-le dans la scène. Dans **{N:Réglages}**, partie **{N:Comportement}**, choisis **{N:Vaisseau}**. Ça marche pour une moto, un vaisseau, un tapis volant...'),

 ('h2', 'Le turbo', 'turbo'),
 ('p', 'Pose un objet sur la piste, par exemple une flèche, et donne-lui le tag `turbo`. Puis ajoute ces deux nœuds :'),
 ('img', 'vaisseau/{langue}/turbo.png', 'La moto touche une flèche : 45 km/h de plus pendant 1,3 seconde'),
 ('p', "Le nœud **{N:Turbo (véhicule 3D)}** marche aussi avec une voiture. Freiner coupe l'effet."),

 ('h2', 'Commander la moto avec des nœuds', 'commander'),
 ('p', 'Le nœud **{N:Commander le véhicule (3D)}** conduit à la place du joueur. Exemple : la moto attend 3 secondes avant de partir.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Un départ arrêté, comme dans une vraie course'),
 ('ul', [
  "**{N:L'arrêter}** : elle freine et ne répond plus. **{N:Laisser conduire}** : le joueur reprend la main.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}** : pour une scène de cinéma ou un pilote à toi.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}** : la direction seulement.',
  "**{N:Remettre sur la piste}** : elle est reposée au milieu du circuit, à l'arrêt, dans le bon sens.",
 ]),
 ('att', "Un ordre dure jusqu'à **{N:Laisser conduire}**. Si le joueur ne peut plus conduire, c'est ce nœud qui manque."),
 ('p', 'Ton personnage peut aussi monter sur la moto et en descendre (version 319) : lis [Monter dans un véhicule](guide:monter).'),

 ('h2', 'Si ça ne marche pas', 'souci'),
 ('ul', [
  "**{N:Vaisseau} n'est pas dans la liste** : il n'existe que dans une scène 3D.",
  "**Elle recule quand j'accélère** : l'avant de ton modèle est du mauvais côté. Retourne-le dans un logiciel 3D, ou prends-en un autre.",
  '**Elle traverse un mur** : règle le mur sur **{N:Solide (ne bouge pas)}**.',
  "**Le turbo ne fait rien** : le tag de l'objet et celui du nœud doivent être écrits pareil.",
 ]),

 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', "Ajoute des adversaires : [Faire une course](guide:course). Dessine tes propres boutons et colle-les aux bords de l'écran : [Boutons et interface](guide:interface#hud). Dessine le désert : [Terrain 3D](guide:terrain)."),
]
