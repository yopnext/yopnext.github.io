"""Guide « Parents, enfants et groupes » (YopNext), langue fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Parents, enfants et groupes"
MENU = "Parents et groupes"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, un objet peut avoir un parent : l'épée suit le héros, la barre de vie suit l'ennemi. Les groupes rangent la liste des objets et se cachent ou se bloquent d'un seul geste."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 294."
PIED = "YopNext · Parents et groupes"
BLOCS = [

 ('h2', "À quoi ça sert", 'but'),
 ('p', "Un **enfant** suit son **parent** : quand le parent bouge, tourne, grandit ou se retourne, l'enfant fait pareil. C'est parfait pour une épée dans la main d'un héros, un chapeau, une barre de vie au-dessus d'un ennemi ou les flammes d'un vaisseau."),
 ('p', "Un **groupe**, lui, ne fait rien bouger : il sert à ranger la liste des objets, comme un dossier."),

 ('h2', "1. Donner un parent à un objet", 'parent'),
 ('p', "Il y a deux façons, choisis celle que tu préfères."),
 ('ul', [
  "**Par le menu** : touche l'objet, ouvre **{N:Réglages}**, puis la partie **{N:Place}**. Tout en bas, le menu **{N:Parent}** montre les objets de la scène : touche celui qui doit être le parent.",
  "**En glissant** : dans **{N:Objets de la scène}**, garde le doigt posé un instant sur une ligne, puis glisse-la sur l'objet qui doit être son parent. Une petite étiquette te dit ce qui va se passer.",
 ]),
 ('img', 'parents_1.jpg', "On glisse « Sol 2 » sur « Plateforme » : l'étiquette l'annonce. À droite, le menu {N:Parent}"),
 ('tip', "Une erreur ? Touche **↶** : tout revient comme avant."),

 ('h2', "2. Lire la liste des objets", 'liste'),
 ('ul', [
  "Un enfant est écrit sous son parent, décalé, avec un petit coude **└**.",
  "La flèche **▼** devant un parent replie ses enfants, pour gagner de la place. Touche-la encore pour les revoir.",
  "Un enfant peut lui-même avoir des enfants.",
 ]),

 ('h2', "3. Enlever un parent", 'enlever'),
 ('p', "Dans le menu **{N:Parent}**, choisis **{N:(aucun)}**. Ou glisse la ligne de l'enfant sur un endroit vide de la liste : l'étiquette dit **{N:libre}**."),
 ('img', 'parents_2.jpg', "Le menu {N:Parent} déroulé : {N:(aucun)} enlève le parent"),

 ('h2', "4. Ce que l'enfant suit", 'suit'),
 ('ul', [
  "**La place** : il se déplace avec son parent.",
  "**La rotation** : il tourne autour de son parent.",
  "**La taille** : il grandit et rétrécit avec lui.",
  "**Le miroir** (en 2D) : quand le héros se retourne pour partir à gauche, son épée passe de l'autre côté.",
 ]),
 ('p', "Cela marche dans l'éditeur et pendant le jeu. L'enfant reste libre : tes nœuds peuvent toujours le bouger, il est simplement emporté en plus par son parent."),
 ('tip', "**{N:Dupliquer}** un parent copie aussi ses enfants. Si tu supprimes un parent, ses enfants ne sont pas supprimés : ils remontent d'un cran."),

 ('h2', "5. Ranger avec des groupes", 'groupes'),
 ('ul', [
  "Touche un objet, puis **{N:Nouveau groupe}** : il entre dans un nouveau groupe.",
  "Pour ajouter un autre objet, glisse sa ligne sur le titre du groupe, ou choisis le groupe dans le menu **{N:Groupe}** des **{N:Réglages}**.",
  "Touche le titre du groupe pour changer son nom, ou **{N:Défaire}** pour l'enlever (les objets restent).",
  "L'œil et le cadenas du titre cachent ou bloquent tous les objets du groupe d'un coup.",
  "La flèche **▼** replie le groupe.",
 ]),

 ('h2', "Bon à savoir", 'savoir'),
 ('ul', [
  "Un objet ne peut pas être le parent de son propre parent : YopNext ne le propose pas.",
  "Un enfant n'a pas de menu **{N:Groupe}** : il est rangé avec son parent.",
  "Le miroir suivi marche en 2D, avec une image ou une suite d'images.",
  "Si l'enfant a aussi une façon de bouger avec de la physique (il tombe, il roule), il est tiré par les deux : préfère **{N:Décor (traversable)}** pour un enfant.",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Tous les réglages de la fenêtre sont dans [Les réglages d'un objet](guide:objet). Pour un objet fait de plusieurs pièces qu'on réutilise, regarde [Créer un prefab](guide:prefab)."),
]
