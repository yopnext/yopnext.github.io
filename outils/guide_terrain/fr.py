"""Guide « terrain » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Créer un paysage en 3D dans YopNext"
MENU = "Terrain 3D"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Montagnes, rivières, forêts : sculpter, peindre et planter un paysage 3D au doigt dans YopNext, puis marcher dessus dans le jeu."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 304. Les captures sont en français."
PIED = "YopNext · Terrain 3D"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Avec cet outil, tu fabriques le sol de ton jeu 3D au doigt : montagnes, vallées, chemins, forêts, lacs. Tu peux aussi partir d'un paysage tout fait et le retoucher."),
 ('h2', "Ton premier paysage en 1 minute", 'ouvrir'),
 ('ol', [
  "Ouvre une scène 3D, puis **{N:Outils}** → **{N:Terrain 3D...}**.",
  "Dans l'onglet **{N:Relief}**, choisis un modèle dans la liste sous **{N:Tout le terrain}** : **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** ou **{N:Falaises}**.",
  "Touche **{N:Créer}**. Le paysage arrive, déjà en couleurs.",
 ]),
 ('img', 'terrain_1.jpg', "L'onglet {N:Relief}, avec le modèle {N:Montagnes}"),
 ('tip', "Un doigt peint, deux doigts bougent la vue. Le bouton **{N:Vue}** permet de tourner autour avec un seul doigt, **{N:Dessus}** montre tout d'en haut. **↶** défait le dernier trait."),
 ('h2', "Sculpter le sol", 'relief'),
 ('p', "Choisis un outil, puis glisse le doigt sur le sol. Plus tu insistes, plus il agit :"),
 ('ul', [
  "**{N:Monter}** et **{N:Creuser}** : une colline, un trou. Les six ronds jaunes changent la forme du pinceau.",
  "**{N:Aplatir}** : un endroit plat, pour poser une maison ou une route.",
  "**{N:Lisser}** : adoucit les pentes trop raides.",
  "**{N:Bosses}** : un sol irrégulier, plus naturel.",
  "**{N:Paliers}** : de grandes marches.",
  "**{N:Taille}** et **{N:Force}** : la largeur du pinceau et sa puissance.",
 ]),
 ('p', "**{N:Plat}** remet tout à zéro, **{N:Tout lisser}** adoucit tout le paysage. **{N:Image → relief}** fabrique le relief avec une image en gris de ton projet : noir = en bas, blanc = en haut."),
 ('tip', "Les objets posés sur le sol montent et descendent avec lui."),
 ('h2', "Peindre le sol", 'peinture'),
 ('img', 'terrain_2.jpg', "L'onglet {N:Peinture} : un chemin de terre peint au doigt"),
 ('p', "Tu as quatre couches. Touche une couche, choisis son image dessous (herbe, terre, roche, sable, neige...), puis peins."),
 ('ul', [
  "**{N:Couleurs automatiques}** : YopNext peint tout seul selon la hauteur et la pente. Dès que tu peins à la main, la case se décoche.",
  "**{N:Remplir}** : met la couche choisie partout.",
  "**Tes propres images** : importe-les en PNG dans les Assets, dossier **{N:Images}**. Elles arrivent après celles de YopNext, avec la flèche ▶.",
 ]),
 ('h2', "Planter des arbres et des rochers", 'plantes'),
 ('img', 'terrain_3.jpg', "L'onglet {N:Plantes} : sapins, arbres et rochers mélangés"),
 ('ol', [
  "Touche ce que tu veux planter. Tu peux en choisir plusieurs, YopNext les mélange.",
  "Touche **{N:Planter}**, puis glisse le doigt sur le sol. **{N:Densité}** les serre plus ou moins, **{N:Grandeur}** change leur taille.",
  "Pour en enlever, touche **{N:Arracher}** et repasse dessus.",
 ]),
 ('tip', "Tes modèles 3D importés sont là aussi. Il y a 2 000 plantes au plus. Ce sont des décors : le joueur les traverse et un nœud ne peut pas les choisir. Pour un arbre qui bloque, pose un vrai objet."),
 ('h2', "Ajouter de l'eau", 'eau'),
 ('img', 'terrain_4.jpg', "L'onglet {N:Eau} : une île, un lagon"),
 ('p', "Coche **{N:Eau}** : elle remplit tout ce qui est plus bas que sa hauteur. Pour un lac, creuse un trou ; pour une rivière, un long creux."),
 ('ul', [
  "**{N:Hauteur}** : monte ou descend le niveau de l'eau.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}** : des couleurs toutes prêtes. **{N:Autre...}** : la couleur que tu veux.",
  "**{N:Opacité}** et **{N:Vagues}** : voir le fond ou non, et le mouvement de l'eau.",
 ]),
 ('h2', "Dans le jeu", 'jeu'),
 ('img', 'terrain_6.jpg', "Le paysage en jeu"),
 ('p', "Ferme l'outil avec la croix, puis touche **{N:▶  Jouer}** : le terrain est déjà solide, il n'y a rien à régler."),
 ('ul', [
  "Un **{N:Personnage (joystick, saut)}** marche sur les pentes, un objet **{N:Tombe (gravité)}** roule jusqu'en bas.",
  "Un simple décor posé sur le sol suit aussi le relief quand un nœud le déplace.",
  "L'eau ne bloque pas et ne noie pas. Pour réagir quand le joueur y entre, pose dedans un {N:Cube} en **{N:Décor (traversable)}**, opacité 0, et sers-toi du nœud **{N:Quand se touchent}**.",
 ]),
 ('h2', "Garder et réutiliser un paysage", 'maps'),
 ('img', 'terrain_5.jpg', "L'onglet {N:Réglages} : nom de la map, taille du terrain et vues"),
 ('p', "Dans **{N:Réglages}**, écris un nom et touche **{N:Enregistrer}** : ton paysage est rangé dans les Assets, dossier **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}** : pose une map gardée dans la scène ouverte. C'est une copie : modifier la scène ne change pas la map.",
  "**{N:Taille du terrain}** : 100, 200 ou 300 m de côté. Plus il est grand, moins le relief est détaillé.",
  "**{N:Partager}**, dans les Assets : envoie ta map à quelqu'un, il l'ouvre avec **{N:Importer...}**.",
 ]),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'outil ne s'ouvre pas** : il lui faut une scène 3D.",
  "**Le jeu rame** : mets moins de plantes, et décoche **{N:Ombres des plantes}** dans **{N:Réglages}**.",
  "**Un objet est enterré ou flotte** : choisis-le et change sa position **Y** (la hauteur).",
  "**Mon doigt bouge la vue au lieu de peindre** : le bouton **{N:Vue}** est allumé, touche-le.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Lis aussi [Construire avec la grille](guide:grille), [Caméra d'une scène 3D](guide:camera-3d) et [Faire une voiture](guide:voiture) : elle roule très bien dans les collines."),
]
