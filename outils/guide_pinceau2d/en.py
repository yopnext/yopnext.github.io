"""Guide « Peindre un décor (2D) » (YopNext), langue : en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Paint your scenery in 2D in YopNext: brush, rectangle and eraser"
MENU = "Painting scenery (2D)"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Paint the scenery of your 2D game with your finger in YopNext: brush, rectangle and eraser, cell by cell. Each image can be simple background, solid ground or an object to collect."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 328."
PIED = "YopNext · Painting scenery (2D)"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "Instead of placing images one by one, you paint them with your finger: a floor, a wall or a row of coins in a single gesture. And you choose what the hero can or cannot walk through."),

 ('h2', "Open the brush", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "The bar at the bottom: the tools, then your images"),
 ('ol', [
  "In a 2D scene, tap **{N:+ Ajouter...}**, then **{N:Outils}**, **{N:Pinceau de décor}** and **{N:Ajouter}**.",
  "The grid turns on and a bar opens at the bottom of the screen.",
  "Tap an image. To add a new one, tap the first tile of the bar.",
 ]),
 ('tip', "Another way: the grid window has a **{N:Peindre avec cette grille...}** button. To choose the cell size, read [The snap grid (2D)](guide:grille-2d)."),

 ('h2', "Paint, fill, erase", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "The stone wall is drawn during the gesture, with its size in cells"),
 ('ul', [
  "**{N:Pinceau}**: tap a cell, or drag your finger to fill several.",
  "**{N:Rectangle}**: drag from one corner to the other, and the whole inside is filled.",
  "**{N:Gomme}**: drag over what is painted to remove it. Anything you placed another way is safe.",
  "**−** and **+**: a large image, such as a tree, can take several cells.",
 ]),
 ('tip', "Drag with two fingers to move the view, and tap ↶ to undo the last gesture."),

 ('h2', "Background, solid or object?", 'choix'),
 ('p', "Before painting, choose what the image will do:"),
 ('ul', [
  "**{N:Décor}**: the hero walks in front of it, nothing blocks. For a tree, a bush, a flower.",
  "**{N:Solide}**: the hero walks on it and bumps into it. For a floor or a wall.",
  "**{N:Objet}**: each cell becomes a real object, for a coin to collect or an enemy. Set up the first one properly (its tag, its behaviour): the next ones are copies of it.",
 ]),
 ('att', "**Careful: what you paint as {N:Objet} does NOT go on the layer.** It is all explained in [Layers](guide:pinceau-2d#calques)."),
 ('p', "While the bar is open, solid pieces have an orange outline and objects a purple one. These colours are never shown during the game. Each image keeps its own choice."),
 ('tip', "**This choice applies to the next images you paint.** If you switch the brick from **{N:Décor}** to **{N:Solide}**, the bricks already painted do not change: the new ones will be solid. For the old ones, read [Change what is already painted](guide:pinceau-2d#changer)."),

 ('h2', "Change what is already painted", 'changer'),
 ('img', 'pinceau2d_3.jpg', "The first brick is now background, the other two are still solid"),
 ('ol', [
  "Tap the image in the bar, then **{N:Décor}**, **{N:Solide}** or **{N:Objet}**. Nothing changes in the scene yet.",
  "Slide your finger over the pieces to change: only those change.",
  "Or tap **{N:Tout changer (%1)}**: all the pieces of this image change. The number tells you how many.",
 ]),
 ('tip', "Look at the orange outline: if it disappears, the hero can now walk through that piece."),

 ('h2', "Paint with an image sheet", 'planche'),
 ('p', "A sheet is one large image full of small drawings: floors, trees, houses. YopNext cuts it up by itself."),
 ('img', 'pinceau2d_4.jpg', "The tree is picked whole from the sheet, then painted on the bricks"),
 ('ol', [
  "Tap the **{N:Planche}** tile of the bar, then choose your image. You can also import one.",
  "The sheet opens next to the scene, or above the bar if you hold the screen upright. Tap a drawing: it is picked whole, even if it covers several tiles.",
  "Paint in the scene right away. The sheet stays open until you tap its cross.",
 ]),
 ('img', 'pinceau2d_5.jpg', "An area of three tiles picked in a single gesture, then painted with a single tap"),
 ('ul', [
  "**Drag over the sheet**: the whole area is picked, as one large image.",
  "**{N:Carreau}**: if the cutting is off, change the size with − and +. **{N:Écart}** is for sheets with an empty space between the drawings.",
  "**{N:Garder dans le bandeau}**: the chosen drawing is stored in the bar, so you can find it with the sheet closed. **{N:Enlever du bandeau}** takes it out.",
 ]),
 ('tip', "A full tile, such as earth, starts as **{N:Solide}**; a tree or a flower starts as **{N:Décor}**. You can choose something else before painting."),

 ('h2', "Layers: in front or behind", 'calques'),
 ('p', "A layer is like a transparent sheet: you paint the background on one, the floor on another. The brush, the rectangle and the eraser only act on the chosen layer, without harming the others."),
 ('att', "**WHAT YOU PAINT AS {N:Objet} DOES NOT GO ON THE LAYER.** Some images, such as the ball or the daisy, start as **{N:Objet}** by themselves. To paint on the layer, tap **{N:Décor}** or **{N:Solide}** first."),
 ('img', 'pinceau2d_7.jpg', "Painted as an object, the daisy is placed on its own: it is not on the “Sol” layer, and the message says so"),
 ('img', 'pinceau2d_6.jpg', "The layers window: what is at the top of the list is in front, and the hero's name shows where the hero stands"),
 ('ol', [
  "In the bar, tap the orange button **{N:Calque : %1}**: the list opens.",
  "Tap the name of a layer to paint on it. Its name shows in the bar.",
  "To add one, tap **+** next to the orange button, or **+ {N:Calque}** at the bottom of the list.",
 ]),
 ('ul', [
  "**The eye**: hides the layer while you paint. In the game, it still shows.",
  "**The padlock**: protects the layer, the brush and the eraser no longer touch it.",
  "**▲ and ▼**: move the layer in front or behind, even compared to the hero.",
  "**The pencil**: changes its name.",
  "**The bin**: deletes the layer and everything painted on it. ↶ brings it back.",
 ]),
 ('tip', "The **{N:Calques}** window moves by its title and grows by its edges. **−** shrinks it, and it comes back to the same place next time."),
 ('tip', "Painting over an image of the same layer replaces it. To put a flower in front of a wall without erasing the wall, paint it on another layer."),
 ('tip', "To move a whole layer, close the bar, tap its name in the list of scene objects, then drag it."),

 ('h2', "Move the bar out of the way", 'bandeau'),
 ('ul', [
  "**The four arrows, on the left**: drag them to move the bar. A simple tap sends it to the top or the bottom of the screen.",
  "**The diagonal arrow, on the right**: pull it to enlarge the bar and see more images. A simple tap works too.",
  "**The triangle**: it folds up, so you can see the scene better.",
  "**The cross**: it closes. To carry on later, tap your **{N:Décor peint}** in the scene, then **{N:Peindre...}** in its settings.",
 ]),

 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**My drawing is not on the layer**: it is painted as **{N:Objet}**. Choose **{N:Décor}** or **{N:Solide}**, then paint again.",
  "**Nothing gets painted**: the chosen layer is hidden or protected. Open the list, then tap its eye or its padlock.",
  "**The hero falls through the floor**: it has no orange outline. Choose its image, tap **{N:Solide}**, then **{N:Tout changer (%1)}**.",
  "**The hero bumps into a tree**: the opposite case, choose **{N:Décor}** for that tree.",
  "**My finger moves the view instead of painting**: no tool is on. Tap **{N:Pinceau}**.",
  "**I cannot collect a coin**: it is painted as background. Choose **{N:Objet}**, then use the **{N:Quand se touchent}** node.",
 ]),
 ('p', "In 3D, the grid has its own brush: read [Building with the grid (3D)](guide:grille)."),
]
