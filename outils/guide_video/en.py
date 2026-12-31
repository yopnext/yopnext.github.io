"""Guide « video » (YopNext), langue : en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Put a video in your game with YopNext"
MENU = "Video"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "An intro, a cutscene or a TV screen: import a video into YopNext, place it in the scene and control it with nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 304. The screenshots are in French."
PIED = "YopNext · Video"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "An intro before the menu, a film scene between two levels, a TV in a background: you place the video in a 2D scene like a picture, and nodes control it."),
 ('h2', "Importing and placing the video", 'importer'),
 ('ol', [
  "Tap **{N:Outils}** → **{N:Assets...}**, then the **{N:Vidéos}** folder.",
  "Tap **{N:Importer...}** and choose your file: MP4 or WebM, 50 MB at most.",
  "Tap the video, then **{N:Placer}**: it arrives in the open 2D scene. Enlarge it with its handles.",
 ]),
 ('h2', "The settings", 'regler'),
 ('img', 'video_1.jpg', "In {N:Réglages}, {N:Apparence} section: the settings of the video"),
 ('ul', [
  "**{N:Vidéo}**: the file to play.",
  "**{N:Jouer au démarrage}**: {N:Oui} = it starts by itself when the scene begins. {N:Non} = it waits for a node.",
  "**{N:En boucle}**: it starts again endlessly. Good for a TV or an animated background.",
  "**{N:Volume (%)}**: 0 = no sound.",
 ]),
 ('tip', "In the editor, you see a dark screen with ▶: this is normal, the video only plays in the game. It keeps its shape: if the object has a different one, there are black bars."),
 ('h2', "An intro, then the game", 'intro'),
 ('p', "Make a scene with only the video, big enough to fill the yellow frame. Leave **{N:Jouer au démarrage}** on {N:Oui} and **{N:En boucle}** on {N:Non}. At the end, we change scene:"),
 ('img', 'video/{langue}/intro.png', "When the video is over, the game begins"),
 ('p', "Think of those who have already seen it: add a small “Skip” button."),
 ('img', 'video/{langue}/passer.png', "A button to skip the intro"),
 ('img', 'video_2.jpg', "In the game: the video fills the screen"),
 ('h2', "Controlling the video with nodes", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "One button to play, one button to pause"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était}, or {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: the picture stays, the sound stops.",
  "**{N:Arrêter la vidéo}**: pause, and back to the beginning.",
  "**{N:Quand la vidéo est finie}**: starts what comes next. A looping video never ends.",
 ]),
 ('h2', "Good to know", 'savoir'),
 ('ul', [
  "The video goes in a 2D scene. To show it during a 3D game, put it in a [HUD](guide:interface#hud).",
  "It works on Android and in a web game. **On PC (Windows), it does not play yet.**",
  "Four videos can play at the same time, no more.",
  "A video adds its full weight to your game. 1280 × 720 is more than enough.",
 ]),
 ('h2', "If it does not work", 'souci'),
 ('ul', [
  "**The screen stays black**: the device cannot read this file. Convert it to MP4 (H.264), 1280 × 720.",
  "**The file is refused**: it is over 50 MB, or it is neither an MP4 nor a WebM. A .mov or .avi file must be converted.",
  "**No sound in a web game**: the browser waits for the player to touch the screen a first time.",
  "**Nothing happens at the end**: **{N:En boucle}** is on {N:Oui}.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open “Video test”: four buttons show each node. Read also [Novel mode](guide:novel) to tell a story between two videos."),
]
