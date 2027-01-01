TITRE = 'Des ennemis qui contournent les murs dans YopNext'
MENU = 'Ennemis qui contournent les murs (2D)'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = "Dans YopNext, un ennemi trouve tout seul son chemin jusqu'au héros : il contourne les murs et passe par les portes ouvertes. Avec un seul nœud, ou sans nœud avec une patrouille."
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 320. Les captures sont en français.'
PIED = 'YopNext · Ennemis qui contournent les murs (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "Dans un donjon ou un labyrinthe vu de dessus, l'ennemi cherche son chemin tout seul. Tu n'as ni cases ni points à placer : il regarde tes murs."),
 ('img', 'contourner_1.jpg', 'Le rouge a contourné les murs pour rejoindre le héros bleu. Le gris va tout droit : il reste collé'),

 ('h2', 'Avec un nœud', 'noeud'),
 ('ol', [
  'Pose ton héros et règle-le sur **{N:Personnage vu de dessus}**. Règle tes murs sur **{N:Solide (ne bouge pas)}**.',
  "Pose l'ennemi et règle-le aussi sur **{N:Personnage vu de dessus}**, avec **{N:Commandes}** sur **{N:Aucune}**.",
  "Dans les nœuds, relie **{N:Au démarrage}** à **{N:Poursuivre}** : d'abord l'ennemi, puis le héros.",
  'Touche **{N:▶  Jouer}** et cache-toi derrière un mur : il fait le tour.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Deux nœuds suffisent'),
 ('ul', [
  "**{N:Contourne les murs}** ou **{N:Va tout droit}** : un nœud neuf contourne. Dans tes anciens projets, rien ne change : il va tout droit tant que tu ne choisis pas l'autre.",
  "**{N:Sans passage : s'approche}** : si tout est fermé, il va le plus près possible du héros.",
  "**{N:Sans passage : attend}** : si tout est fermé, il ne bouge plus. Il repart dès qu'un passage s'ouvre.",
 ]),

 ('h2', 'Un garde qui fait sa ronde, sans nœud', 'patrouille'),
 ('ol', [
  'Règle le garde sur **{N:Patrouille}**, puis touche **{N:Réglages...}**.',
  'Mets **{N:Départ vers}** sur **{N:Haut}** ou **{N:Bas}** : il peut alors aller dans tous les sens.',
  'Écris une distance dans **{N:Poursuit le héros (m)}**, par exemple `5`.',
  "Deux réglages apparaissent : **{N:Devant un mur}** (choisis **{N:Contourne}**) et **{N:Sans passage}** ({N:S'approche} ou {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'La patrouille et ses deux réglages : {N:Devant un mur} et {N:Sans passage}'),
 ('p', 'Quand le héros est trop loin, le garde rentre à sa place, en contournant les murs, et reprend sa ronde.'),

 ('h2', 'Ce qui compte comme un mur', 'murs'),
 ('ul', [
  'Les objets réglés sur **{N:Solide (ne bouge pas)}**, le décor solide peint au pinceau et les [zones à plusieurs points](guide:zone-points) qui bloquent.',
  'Pas un mur : le **{N:Décor (traversable)}**, et un objet où **{N:Capteur (détecte, sans choc)}** est coché.',
  "Une caisse réglée sur **{N:Tombe (gravité)}** n'est pas un mur non plus : l'ennemi la pousse.",
  "L'ennemi tient compte de sa taille : un gros monstre ne passe pas dans un petit trou.",
 ]),
 ('tip', "Une porte qui s'ouvre ou se ferme pendant le jeu change son chemin : il le cherche de nouveau tout seul."),

 ('h2', 'Si ça ne marche pas', 'souci'),
 ('ul', [
  '**Il reste collé au mur** : regarde si le nœud est bien sur **{N:Contourne les murs}**.',
  "**Il ne bouge pas** : le passage est peut-être trop étroit pour lui. Rends l'ennemi plus petit ou élargis le couloir.",
  '**Il traverse les murs** : tes murs sont en **{N:Décor (traversable)}**. Règle-les sur **{N:Solide (ne bouge pas)}**.',
  '**Je ne vois pas {N:Devant un mur}** : il faut **{N:Départ vers}** sur **{N:Haut}** ou **{N:Bas}**, et une distance dans **{N:Poursuit le héros (m)}**.',
  "**Mon jeu est vu de côté, ou en 3D** : là, l'ennemi va toujours tout droit.",
  "**Mes ennemis se marchent dessus** : ils contournent les murs, mais ne s'évitent pas entre eux.",
 ]),

 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', 'Dans **{N:Exemples}**, ouvre « Les gardes du donjon » et ferme la porte pour les voir changer de chemin. Lis aussi [Comportement](guide:comportement#patrouille) et [Peindre un décor](guide:pinceau-2d).'),
]
