"""Guide « La grille aimantée (2D) » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "La grille aimantée en 2D dans YopNext"
MENU = "La grille aimantée (2D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Affiche une grille sur ta scène 2D dans YopNext : plateformes, pièges et décors se collent aux cases, bord à bord, sans trou. Taille, couleur et départ réglables."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 310."
PIED = "YopNext · La grille aimantée (2D)"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Dans une scène 2D, la grille aimantée aide à poser les objets droit et bord à bord : plateformes, sols, pièges, caisses. Pendant le jeu, elle ne se voit jamais."),

 ('h2', "Allumer la grille", 'allumer'),
 ('img', 'grille2d_1.jpg', "La grille allumée, avec sa fenêtre : le bouton quadrillage est bleu"),
 ('ol', [
  "Ouvre une scène 2D et touche le bouton quadrillage, en haut, à côté de **{N:Déplacer}**. Il devient bleu et la fenêtre s'ouvre.",
  "Touche un objet pour le choisir. La fenêtre dit combien de cases il prend.",
  "Glisse-le : il se colle à la case la plus proche.",
 ]),
 ('tip', "Allumer la grille ne déplace rien. La croix ferme la fenêtre, mais la grille reste allumée : touche le bouton quadrillage pour revoir la fenêtre, et encore une fois pour éteindre."),

 ('h2', "Poser, dupliquer, agrandir", 'poser'),
 ('ul', [
  "**Glisser** : la place où l'objet va se poser s'affiche en bleu. Il est toujours posé par le bas sur une ligne : une petite caisse touche bien le sol.",
  "**{N:Dupliquer}** : la copie se met juste à côté, à la première place libre.",
  "**Tirer une poignée** : le bord s'arrête sur une ligne, celui d'en face ne bouge pas.",
  "**Ajouter un objet** : il arrive déjà dans une case.",
 ]),
 ('img', 'grille2d_2.jpg', "Pendant le geste, la case est bleue"),
 ('img', 'grille2d_3.jpg', "Une plateforme dupliquée deux fois : aucun trou"),

 ('h2', "Choisir la taille des cases", 'taille'),
 ('ul', [
  "**−** et **+**, ou écris un nombre dans **{N:Cases (px)}**. 100 pixels font 1 mètre : l'écran du jeu fait alors 16 × 9 cases.",
  "**{N:Comme l'objet}** : les cases prennent la taille de l'objet choisi.",
  "**{N:Coller l'objet}** : met l'objet choisi dans la case la plus proche. Pratique pour un niveau déjà commencé.",
  "**{N:Voir}** et **{N:Aimanter}** se règlent à part : tu peux voir la grille sans que les objets s'y collent.",
 ]),
 ('tip', "Pour remplir tout un niveau au doigt, lis [Peindre un décor (2D)](guide:pinceau-2d)."),

 ('h2', "Les autres réglages", 'reglages'),
 ('img', 'grille2d_4.jpg', "Touche {N:Plus...} pour tout voir"),
 ('ul', [
  "**{N:Cases carrées}** : éteins-le pour choisir la largeur et la hauteur séparément.",
  "**{N:Couleur}**, **{N:Visibilité}** et **{N:Épaisseur}** : pour bien voir la grille sur ton décor.",
  "**{N:Devant les objets}** ou **{N:Derrière les objets}** : où la grille est dessinée.",
  "**{N:Au centre}** : une case au milieu de la scène, comme les cases du nœud **{N:Placer sur la case}**. **{N:À l'objet}** : la grille part de l'objet choisi.",
  "**{N:Le dessin}** : le vide autour d'une image ne compte pas. **{N:Toute l'image}** : il compte.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'objet dépasse de sa case** : sa taille n'est pas un nombre entier de cases. Tire une poignée, ou touche **{N:Comme l'objet}**.",
  "**Il reste un trou entre deux images** : dans **{N:Plus...}**, choisis **{N:Le dessin}**.",
  "**Un seul côté tombe juste quand j'agrandis** : l'objet garde ses proportions. Éteins la chaîne, à côté de **{N:Largeur, hauteur}**.",
  "**Les poignées ne se collent pas** : l'objet est tourné de travers.",
 ]),
 ('p', "En 3D, la grille a aussi des étages, un pinceau et un rectangle : lis [Construire avec la grille (3D)](guide:grille)."),
]
