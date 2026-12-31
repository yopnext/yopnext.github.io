"""Guide « terrain » (YopNext), langue : en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Create a 3D landscape in YopNext"
MENU = "3D terrain"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Mountains, rivers, forests: sculpt, paint and plant a 3D landscape with your finger in YopNext, then walk on it in the game."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 304. The screenshots are in French."
PIED = "YopNext · 3D terrain"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "With this tool, you make the ground of your 3D game with your finger: mountains, valleys, paths, forests, lakes. You can also start from a ready-made landscape and change it."),
 ('h2', "Your first landscape in 1 minute", 'ouvrir'),
 ('ol', [
  "Open a 3D scene, then **{N:Outils}** → **{N:Terrain 3D...}**.",
  "In the **{N:Relief}** tab, choose a model in the list under **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** or **{N:Falaises}**.",
  "Tap **{N:Créer}**. The landscape appears, already coloured.",
 ]),
 ('img', 'terrain_1.jpg', "The {N:Relief} tab, with the {N:Montagnes} model"),
 ('tip', "One finger paints, two fingers move the view. The **{N:Vue}** button lets you turn around with one finger, **{N:Dessus}** shows everything from above. **↶** undoes the last stroke."),
 ('h2', "Sculpting the ground", 'relief'),
 ('p', "Choose a tool, then slide your finger on the ground. The longer you insist, the more it does:"),
 ('ul', [
  "**{N:Monter}** and **{N:Creuser}**: a hill, a hole. The six yellow circles change the shape of the brush.",
  "**{N:Aplatir}**: a flat place, for a house or a road.",
  "**{N:Lisser}**: softens slopes that are too steep.",
  "**{N:Bosses}**: uneven, more natural ground.",
  "**{N:Paliers}**: big steps.",
  "**{N:Taille}** and **{N:Force}**: the width of the brush and its power.",
 ]),
 ('p', "**{N:Plat}** resets everything, **{N:Tout lisser}** softens the whole landscape. **{N:Image → relief}** makes the relief from a grey picture of your project: black = low, white = high."),
 ('tip', "Objects placed on the ground go up and down with it."),
 ('h2', "Painting the ground", 'peinture'),
 ('img', 'terrain_2.jpg', "The {N:Peinture} tab: a dirt path painted with a finger"),
 ('p', "You have four layers. Tap a layer, choose its picture below (grass, dirt, rock, sand, snow...), then paint."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext paints by itself according to height and slope. As soon as you paint by hand, the box is unticked.",
  "**{N:Remplir}**: puts the chosen layer everywhere.",
  "**Your own pictures**: import them as PNG in the Assets, **{N:Images}** folder. They come after YopNext's own, with the ▶ arrow.",
 ]),
 ('h2', "Planting trees and rocks", 'plantes'),
 ('img', 'terrain_3.jpg', "The {N:Plantes} tab: firs, trees and rocks mixed together"),
 ('ol', [
  "Tap what you want to plant. You can choose several, YopNext mixes them.",
  "Tap **{N:Planter}**, then slide your finger on the ground. **{N:Densité}** packs them more or less, **{N:Grandeur}** changes their size.",
  "To remove some, tap **{N:Arracher}** and go over them again.",
 ]),
 ('tip', "Your imported 3D models are there too. There can be 2,000 plants at most. They are scenery: the player walks through them and a node cannot choose them. For a tree that blocks, place a real object."),
 ('h2', "Adding water", 'eau'),
 ('img', 'terrain_4.jpg', "The {N:Eau} tab: an island, a lagoon"),
 ('p', "Tick **{N:Eau}**: it fills everything lower than its height. For a lake, dig a hole; for a river, a long hollow."),
 ('ul', [
  "**{N:Hauteur}**: raises or lowers the water level.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: ready-made colours. **{N:Autre...}**: any colour you like.",
  "**{N:Opacité}** and **{N:Vagues}**: see the bottom or not, and the movement of the water.",
 ]),
 ('h2', "In the game", 'jeu'),
 ('img', 'terrain_6.jpg', "The landscape in the game"),
 ('p', "Close the tool with the cross, then tap **{N:▶  Jouer}**: the terrain is already solid, there is nothing to set."),
 ('ul', [
  "A **{N:Personnage (joystick, saut)}** walks on the slopes, a **{N:Tombe (gravité)}** object rolls down to the bottom.",
  "A simple piece of scenery placed on the ground also follows the relief when a node moves it.",
  "Water does not block and does not drown anyone. To react when the player enters it, place a {N:Cube} in it, set to **{N:Décor (traversable)}**, opacity 0, and use the **{N:Quand se touchent}** node.",
 ]),
 ('h2', "Keeping and reusing a landscape", 'maps'),
 ('img', 'terrain_5.jpg', "The {N:Réglages} tab: map name, terrain size and views"),
 ('p', "In **{N:Réglages}**, write a name and tap **{N:Enregistrer}**: your landscape is stored in the Assets, **{N:Maps 3D}** folder."),
 ('ul', [
  "**{N:Charger}**: puts a saved map in the open scene. It is a copy: changing the scene does not change the map.",
  "**{N:Taille du terrain}**: 100, 200 or 300 m on each side. The bigger it is, the less detailed the relief.",
  "**{N:Partager}**, in the Assets: sends your map to someone, who opens it with **{N:Importer...}**.",
 ]),
 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The tool does not open**: it needs a 3D scene.",
  "**The game is slow**: use fewer plants, and untick **{N:Ombres des plantes}** in **{N:Réglages}**.",
  "**An object is buried or floating**: choose it and change its **Y** position (the height).",
  "**My finger moves the view instead of painting**: the **{N:Vue}** button is on, tap it.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "Read also [Building with the grid](guide:grille), [Camera of a 3D scene](guide:camera-3d) and [Making a car](guide:voiture): it drives very well in the hills."),
]
