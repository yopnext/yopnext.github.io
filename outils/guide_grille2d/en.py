"""Guide « La grille aimantée (2D) » (YopNext), langue : en. Mise en forme : voir outils/generer_site.py."""
TITRE = "The snap grid in 2D in YopNext"
MENU = "The snap grid (2D)"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Show a grid on your 2D scene in YopNext: platforms, traps and scenery snap to the cells, edge to edge, with no gap. Size, colour and start are adjustable."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 310."
PIED = "YopNext · The snap grid (2D)"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "In a 2D scene, the snap grid helps you place objects straight and edge to edge: platforms, floors, traps, crates. It is never shown during the game."),

 ('h2', "Turn on the grid", 'allumer'),
 ('img', 'grille2d_1.jpg', "The grid is on, with its window: the grid button is blue"),
 ('ol', [
  "Open a 2D scene and tap the grid button at the top, next to **{N:Déplacer}**. It turns blue and the window opens.",
  "Tap an object to select it. The window tells you how many cells it takes.",
  "Drag it: it snaps to the nearest cell.",
 ]),
 ('tip', "Turning on the grid moves nothing. The cross closes the window, but the grid stays on: tap the grid button to see the window again, and once more to turn it off."),

 ('h2', "Place, duplicate, resize", 'poser'),
 ('ul', [
  "**Drag**: the place where the object will land is shown in blue. Its bottom always rests on a line: a small crate really touches the floor.",
  "**{N:Dupliquer}**: the copy goes right next to it, in the first free place.",
  "**Pull a handle**: the edge stops on a line, the opposite edge does not move.",
  "**Add an object**: it arrives in a cell already.",
 ]),
 ('img', 'grille2d_2.jpg', "During the gesture, the cell is blue"),
 ('img', 'grille2d_3.jpg', "A platform duplicated twice: no gap"),

 ('h2', "Choose the cell size", 'taille'),
 ('ul', [
  "**−** and **+**, or type a number in **{N:Cases (px)}**. 100 pixels make 1 metre: the game screen is then 16 × 9 cells.",
  "**{N:Comme l'objet}**: the cells take the size of the selected object.",
  "**{N:Coller l'objet}**: puts the selected object in the nearest cell. Handy for a level you have already started.",
  "**{N:Voir}** and **{N:Aimanter}** are separate: you can see the grid without objects snapping to it.",
 ]),
 ('tip', "To fill a whole level with your finger, read [Painting scenery (2D)](guide:pinceau-2d)."),

 ('h2', "The other settings", 'reglages'),
 ('img', 'grille2d_4.jpg', "Tap {N:Plus...} to see everything"),
 ('ul', [
  "**{N:Cases carrées}**: turn it off to choose the width and the height separately.",
  "**{N:Couleur}**, **{N:Visibilité}** and **{N:Épaisseur}**: to see the grid clearly on your scenery.",
  "**{N:Devant les objets}** or **{N:Derrière les objets}**: where the grid is drawn.",
  "**{N:Au centre}**: one cell in the middle of the scene, like the cells of the **{N:Placer sur la case}** node. **{N:À l'objet}**: the grid starts at the selected object.",
  "**{N:Le dessin}**: the empty space around an image is ignored. **{N:Toute l'image}**: it counts.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The object sticks out of its cell**: its size is not a whole number of cells. Pull a handle, or tap **{N:Comme l'objet}**.",
  "**There is a gap between two images**: in **{N:Plus...}**, choose **{N:Le dessin}**.",
  "**Only one side fits when I resize**: the object keeps its proportions. Turn off the chain next to **{N:Largeur, hauteur}**.",
  "**The handles do not snap**: the object is rotated at an angle.",
 ]),
 ('p', "In 3D, the grid also has storeys, a brush and a rectangle: read [Building with the grid (3D)](guide:grille)."),
]
