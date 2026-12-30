"""Guide « Un décor en parallaxe » (YopNext), langue en. Mise en forme : voir outils/generer_site.py."""
TITRE = "A parallax background"
MENU = "Parallax background"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Give depth to a 2D background in YopNext: the mountains are blurry and move slowly, the ground scrolls fast. Two sliders, no node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 303."
PIED = "YopNext · Parallax background"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "Look out of a train window: the trees rush by, the mountains hardly move. A **parallax** background does the same, and your 2D game gets depth right away. A little blur on what is far away makes it even better."),
 ('img', 'parallaxe_1.jpg', "The same background during the game: mountains and leaves are blurry, the hero is sharp"),
 ('h2', "1. Prepare the images", 'images'),
 ('ol', [
  "You need one image per layer: sky, mountains, hills, ground... Except for the sky, the background of the image must be transparent.",
  "Place them in the scene, then sort them with **Z**: the biggest number is in front.",
  "Use images wider than the screen, or place two copies side by side.",
 ]),
 ('h2', "2. Set each layer", 'regler'),
 ('p', "Tap an image, then open **{N:Réglages}**, section **{N:Apparence}**. Under the opacity, there are two sliders:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = sharp image, 60 = very blurry. You see the result right away in the scene.",
  "**{N:Défilement : %1 %}**: 0 = the image scrolls like the ground, 100 = it stays still on the screen, like a sky. You see it during the game.",
 ]),
 ('img', 'parallaxe_2.jpg', "The mountains are selected: blur 8, scrolling 85"),
 ('h2', "Values to start with", 'valeurs'),
 ('table', ["Layer", "Blur", "Scrolling"], [
  ["Sky", '0', '100'],
  ["Mountains", '8', '85'],
  ["Hills", '4', '60'],
  ["Trees", '2', '30'],
  ["Ground and hero", '0', '0'],
  ["Leaves in front", '12', '0'],
 ]),
 ('tip', "The further away, the bigger both numbers. Then adjust by eye."),
 ('h2', "3. Make the camera move", 'camera'),
 ('p', "If the camera does not move, nothing scrolls. Open **{N:Réglages de la scène...}**, tab **{N:Caméra}**, and pick your hero in **{N:Suivre l'objet}**. Tap **{N:▶  Jouer}** and move forward."),
 ('h2', "Change the blur during the game", 'noeuds'),
 ('p', "The sliders give the starting values. During the game, the **{N:Flou de l'objet}** node changes the blur, and the **{N:Défilement du décor}** node changes the scrolling. When you stop the game, your settings come back."),
 ('tip', "A cloud can scroll and move by itself: give it the **{N:Patrouille}** way of moving with a gravity of 0."),
 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**I cannot see the sliders**: they are there for a 2D image, not for a shape, a text, a button or a 3D object.",
  "**The scrolling slider is missing**: untick **{N:Fixé à l'écran}**.",
  "**Nothing scrolls**: the camera does not move, see step 3.",
  "**The edge of an image shows**: use a wider image, or add a copy next to it.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "The “Parallax test” example, in **{N:Exemples}**, contains this background. The other settings are in [Object settings](guide:objet) and [Scene settings](guide:scene)."),
]
