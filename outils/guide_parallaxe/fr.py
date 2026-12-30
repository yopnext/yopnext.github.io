"""Guide « Un décor en parallaxe » (YopNext), langue fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Un décor en parallaxe"
MENU = "Décor en parallaxe"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Donner de la profondeur à un décor 2D dans YopNext : les montagnes sont floues et bougent lentement, le sol défile vite. Deux curseurs, aucun nœud."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 303."
PIED = "YopNext · Décor en parallaxe"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Regarde par la fenêtre d'un train : les arbres passent vite, les montagnes bougent à peine. Un décor en **parallaxe** fait pareil, et ton jeu 2D a tout de suite de la profondeur. Un peu de flou sur ce qui est loin renforce l'effet."),
 ('img', 'parallaxe_1.jpg', "Le même décor pendant le jeu : montagnes et feuillage sont flous, le héros est net"),
 ('h2', "1. Préparer les images", 'images'),
 ('ol', [
  "Il faut une image par couche : ciel, montagnes, collines, sol... Sauf pour le ciel, le fond de l'image doit être transparent.",
  "Pose-les dans la scène, puis range-les avec **Z** : le plus grand nombre est devant.",
  "Prends des images plus larges que l'écran, ou pose deux copies côte à côte.",
 ]),
 ('h2', "2. Régler chaque couche", 'regler'),
 ('p', "Touche une image, puis ouvre **{N:Réglages}**, partie **{N:Apparence}**. Sous l'opacité, il y a deux curseurs :"),
 ('ul', [
  "**{N:Flou : %1}** : 0 = image nette, 60 = très floue. Le résultat se voit tout de suite dans la scène.",
  "**{N:Défilement : %1 %}** : 0 = l'image défile comme le sol, 100 = elle ne bouge pas à l'écran, comme un ciel. Il se voit pendant le jeu.",
 ]),
 ('img', 'parallaxe_2.jpg', "Les montagnes sont choisies : flou 8, défilement 85"),
 ('h2', "Des valeurs pour commencer", 'valeurs'),
 ('table', ["Couche", "Flou", "Défilement"], [
  ["Ciel", '0', '100'],
  ["Montagnes", '8', '85'],
  ["Collines", '4', '60'],
  ["Arbres", '2', '30'],
  ["Sol et héros", '0', '0'],
  ["Feuillage tout devant", '12', '0'],
 ]),
 ('tip', "Plus c'est loin, plus les deux nombres sont grands. Ensuite, règle à l'œil."),
 ('h2', "3. Faire bouger la caméra", 'camera'),
 ('p', "Sans caméra qui bouge, rien ne défile. Ouvre **{N:Réglages de la scène...}**, onglet **{N:Caméra}**, et choisis ton héros dans **{N:Suivre l'objet}**. Touche **{N:▶  Jouer}** et avance."),
 ('h2', "Changer le flou pendant le jeu", 'noeuds'),
 ('p', "Les curseurs donnent le départ. Pendant le jeu, le nœud **{N:Flou de l'objet}** change le flou, et le nœud **{N:Défilement du décor}** change le défilement. Quand tu arrêtes le jeu, tes réglages reviennent."),
 ('tip', "Un nuage peut défiler et avancer tout seul : donne-lui la façon de bouger **{N:Patrouille}** avec une gravité de 0."),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Je ne vois pas les curseurs** : ils sont là pour une image en 2D, pas pour une forme, un texte, un bouton ou un objet 3D.",
  "**Il manque le défilement** : décoche **{N:Fixé à l'écran}**.",
  "**Rien ne défile** : la caméra ne bouge pas, regarde l'étape 3.",
  "**On voit le bord d'une image** : prends une image plus large, ou ajoute une copie à côté.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "L'exemple « Essai parallaxe », dans **{N:Exemples}**, contient ce décor. Les autres réglages sont dans [Les réglages d'un objet](guide:objet) et [Les réglages de la scène](guide:scene)."),
]
