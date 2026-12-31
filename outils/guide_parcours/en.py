"""Guide « Parcours » (YopNext), langue en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Draw the enemies' path"
MENU = 'Create a path'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'In YopNext, draw with your finger the path that enemies, a car or a guard follow: bends, crossroads, pauses. The “Follow the route” node does the rest.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ For YopNext, from version 309.'
PIED = 'YopNext · Create a path'
BLOCS = [
 ('h2', 'What it is for', 'but'),
 ('p', 'Monsters walking to your castle, a guard on patrol, a train on its rails: you draw a **path** with your finger in the scene, and your objects follow it on their own. It is invisible during the game.'),
 ('h2', '1. Draw the path', 'dessiner'),
 ('ol', ['In a 2D scene, tap **{N:+ Ajouter...}**, then **{N:Créer un parcours}**.', 'A path of 3 points is already there. Tap the scene: it goes on to your finger.', 'Drag a point to move it, or a small **+** to add one in the middle.']),
 ('img', 'parcours_1.jpg', 'The path comes with 3 points: green is the start, red is the end'),
 ('h2', '2. Make a crossroads', 'carrefour'),
 ('ol', ['Tap a point of the path: a **blue arrow** appears next to it.', 'Pull this arrow into an empty spot: it makes a second exit. Pull it to another point: it links to it.', 'The point becomes a diamond, and the window asks how to choose the exit.']),
 ('ul', ['**{N:Au hasard}**: set the chance of each exit with − and +.', '**{N:Chacun son tour}**: the first one takes exit 1, the next one exit 2, and so on.', '**{N:Selon une variable}**: the variable is 1, it is exit 1; it is 2, it is exit 2. Handy for railway points.']),
 ('img', 'parcours_2.jpg', 'A crossroads with two exits: the diamond is the chosen point'),
 ('h2', '3. Adjust the path', 'regler'),
 ('ul', ['**{N:Attendre ici}**: the object stops for a few seconds on this point.', '**{N:Départ ici}**: the path begins at this point.', '**{N:Enlever le point}**: its neighbours join up.', '**{N:Virages arrondis}**: it turns smoothly instead of all at once.', '**{N:Voir passer}**: small dots travel along the path, without starting the game.', '**{N:Fini}** puts the path away. To come back to it: tap it, then **{N:Modifier le parcours...}** in the **{N:Réglages}** window.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, with rounded turns'),
 ('h2', '4. Make an object follow it', 'suivre'),
 ('ol', ['In the nodes, add **{N:Suivre le parcours}** after the event of your choice.', 'Choose the object, then the path: the first one of the scene is already chosen.', 'Start the game: the object goes to the start and sets off.']),
 ('ul', ['At the end: **{N:Une fois}** it stops, **{N:En boucle}** it begins again, **{N:Aller-retour}** it walks back.', 'With several: **{N:En file}**, **{N:Chacun sa voie}** side by side, or **{N:Ils se dépassent}** when one is faster.', 'Its image: **{N:Image retournée}** when it goes left, or **{N:Image qui tourne}** for a car seen from above.']),
 ('img', 'parcours_4.jpg', 'The node: the object, the path, what it does at the end, its speed'),
 ('h2', '5. When it arrives', 'arrivee'),
 ('p', 'The **{N:Quand arrive au bout du chemin}** node fires at each arrival: remove a life, then destroy the enemy, for example. For a wave of monsters, make copies with **{N:Faire apparaître}**, and have each copy follow the path.'),
 ('h2', '6. Use it in another scene', 'autre-scene'),
 ('p', "**{N:Fini}** also stores the path in the project's files: **{N:Assets...}**, folder **{N:Parcours}**. You can rename, duplicate or delete it there."),
 ('ul', ['Open the other scene, then **{N:Assets...}**, folder **{N:Parcours}**: choose it and tap **{N:Placer}**.', 'It is a **copy**: changing it does not change the path of the first scene.', '**{N:Modifier}** opens the drawing again, if this path is in the open scene.']),
 ('img', 'parcours_5.jpg', 'The paths folder, with a small drawing of each path'),
 ('h2', 'Good to know', 'savoir'),
 ('ul', ['A path that comes back to its start goes round forever: it has no end.', '**{N:Course (en boucle)}** works on a path that goes round in a loop, without a crossroads.', 'The path is an object of the list: you can move it, enlarge it or duplicate it.', 'Only in 2D scenes. In 3D, keep **{N:Étapes par tag}**: objects with the same tag are used as steps.']),
 ('h2', 'Going further', 'plus'),
 ('p', 'To stop your characters: [the multi-point zone](guide:zone-points). Other ways to move: [the behavior](guide:comportement).'),
]
