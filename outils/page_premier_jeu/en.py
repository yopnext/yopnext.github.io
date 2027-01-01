"""Page pour débutants « Créer un jeu Android sans programmer », langue : en (traduite par Claude). Mise en forme : voir outils/generer_site.py."""
TITRE = "Make an Android game without coding: your first game, step by step"
MENU = "Make your first Android game"
SOUS_TITRE = "Tutorial for beginners · nothing to know beforehand · free"
DESCRIPTION = "Make a real little Android game without writing code, right on your tablet or phone: a hero who runs and jumps, coins, a score, then your own APK."
DEPUIS = "We use **YopNext**, a free game engine that installs on Android (version 8 or later) or on a Windows PC. [Download YopNext](accueil:essai)"
PIED = "YopNext · Make your first game"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "The game you are going to make: an imp runs, jumps and grabs 3 coins"),
 ("p", "Yes, you can make an Android game **without knowing how to code**, and even **without a computer**. In YopNext, you place objects in a scene, then you connect small cards, called **nodes**, to say what happens: \"when the imp touches a coin, the coin disappears\"."),
 ("p", "By the end of this page, you will have a complete little game that you can install on your phone and give to your friends."),

 ("h2", "1. Create the project", "projet"),
 ("ol", [
  "Install YopNext with the [download button](accueil:essai), then open it.",
  "Tap **{N:+ Créer un projet...}** and type the name of your game.",
  "Keep **2D** and **{N:Paysage (couché)}**, then tap **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "A new 2D project"),
 ("p", "The **yellow frame** shows what the player will see. Your work is saved automatically."),

 ("h2", "2. Add the ground", "sol"),
 ("ol", [
  "Tap **{N:+ Ajouter...}**, then **{N:Formes de base}**, **{N:Carré}** and **{N:Ajouter}**.",
  "On the right, in **{N:Réglages}**, tap the little **chain** next to **{N:Largeur, hauteur}** to turn it off: the width and the height can now be set separately.",
  "Type these numbers: X = `0`, Y = `-4`, width = `16`, height = `1`.",
  "Scroll down a little in **{N:Réglages}**, tap **{N:Couleur}** and choose a green.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "The ground fills the bottom of the yellow frame"),
 ("tip", "A square is already set to **{N:Solide (ne bouge pas)}**: the hero can walk on it. Distances are in metres, and the point 0, 0 is in the middle of the frame."),

 ("h2", "3. Add the hero", "heros"),
 ("ol", [
  "Tap **{N:+ Ajouter...}**, then **{N:Formes de base}**, **{N:Image}** and **{N:Ajouter}**. A strip opens at the bottom.",
  "In the menu of the strip, choose **{N:Images fournies}**, tap **{N:Lutin}**, then close the strip with the cross.",
  "Place it: X = `-5`, Y = `-2.9`.",
  "Scroll down in **{N:Réglages}** to **{N:Comportement}**. Tap **{N:Tombe (gravité)}** and choose **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "One choice, and the imp can run and jump"),
 ("p", "Tap **{N:▶  Jouer}**, at the top right. The buttons **<**, **>** and **{N:Saut}** are already there: your imp runs and jumps! Tap **{N:Arrêter}** to come back."),
 ("tip", "Do you have your own drawings? Choose **{N:Mes images}** in the same menu."),

 ("h2", "4. Add three coins", "pieces"),
 ("ol", [
  "Add a **{N:Pièce}**, the same way as the imp.",
  "In the **{N:Tag}** box, at the very top of **{N:Réglages}**, type `coin`. A tag is a label: it tells the game that this object is a coin.",
  "Set its width to `1`, then place it: X = `-1`, Y = `-2`.",
  "Tap **{N:Dupliquer}**: the copy already has the same tag. Place it: X = `2`, Y = `-1.5`. You will have to jump to get this one.",
  "Tap **{N:Dupliquer}** once more: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "The three coins have the same tag: coin (the third one is hidden by the window, on the right)"),

 ("h2", "5. Show the score", "score"),
 ("p", "The score is a number that the game must remember. We keep it in a **variable**: a box with a name."),
 ("ol", [
  "On the left, tap **{N:Variables...}**, then **{N:+ Variable}**.",
  "Type the name `score`, change nothing else, and tap **{N:Valider}**. Close the window.",
  "Tap **{N:+ Ajouter...}**, then **{N:Textes}**, **{N:Texte}** and **{N:Ajouter}**. Place it at the top: X = `0`, Y = `3.5`.",
  "In the **{N:Le texte}** box, type `Score: {score}`.",
 ]),
 ("tip", "During the game, `{score}` is replaced by the number automatically. Keep the curly brackets { }."),

 ("h2", "6. Collect the coins with 3 nodes", "noeuds"),
 ("p", "This is where others would write code. You just connect three cards. Tap **{N:Nœuds}**, at the top."),
 ("img", "premier_jeu/{langue}/5.jpg", "\"When the imp touches a coin, destroy the coin, then add 1 to the score\""),
 ("ol", [
  "Tap the big **+**, then **{N:Quand touche un tag}** in **{N:Événements}**. On the card, choose **{N:Lutin}**; tap the **{N:Tag}** box, then **coin** in the list, and close with the cross.",
  "Put your finger on the small arrow on the right of the card, pull the wire to the right and let go in an empty spot. The menu opens: choose **{N:Objets}**, then **{N:Détruire}**. The two cards are already connected!",
  "On **{N:Détruire}**, choose **{N:L'objet concerné}**: it is the coin that has just been touched.",
  "Pull a wire from **{N:Détruire}**: **{N:Variables}**, then **{N:Ajouter à variable}**. It already adds 1 to **score**.",
 ]),
 ("p", "Tap **{N:▶  Jouer}**: the coins disappear and the score goes up."),

 ("h2", "7. Show \"You win!\"", "gagne"),
 ("ol", [
  "Pull a wire from **{N:Ajouter à variable}**: **{N:Conditions}**, then **{N:Si variable}**.",
  "Keep **score** and **{N:est au moins}**, and replace `0` with `3`.",
  "Pull a wire from the **{N:oui}** output: **{N:Affichage et sons}**, then **{N:Afficher}**. Type `You win!` in the box.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "If the score is at least 3, show \"You win!\""),

 ("h2", "8. Add a blue sky", "ciel"),
 ("p", "Go back to **{N:Scène}**, then tap **{N:Réglages de la scène...}**, the **{N:Ambiance}** tab, and **{N:Changer}** next to **{N:Fond pendant le jeu}**. Choose a blue."),
 ("img", "premier_jeu/{langue}/8.jpg", "Three coins: you win!"),

 ("h2", "9. Create the APK of your game", "apk"),
 ("p", "An **APK** is the file that installs a game on Android. YopNext builds it right on your tablet or phone, without a computer."),
 ("ol", [
  "Tap **{N:Projet}**, then **{N:Publier le jeu (APK, page web)...}**",
  "Check the name of the game and tap **{N:Exporter le jeu en APK (Android)}**. Choose where to save the file.",
  "Open the file to install your game. Android asks for permission: this is normal for a game that does not come from the Play Store.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "An APK for Android, or a web page that opens anywhere"),
 ("tip", "Working on a PC? The APK is made from an Android device: [move your project from one to the other](guide:pc#passer). The PC can make a Windows game (.exe) or a web page."),

 ("h2", "Frequently asked questions", "questions"),
 ("ul", [
  "**Is it really free?** Yes, YopNext is free to download and contains no ads.",
  "**Do I need a computer?** No. This whole tutorial is done with your finger, on a tablet or a phone.",
  "**Can I make a 3D game?** Yes, with the same nodes: at the start, choose **3D** instead of 2D.",
  "**How do I give my game to a friend?** Send them the APK file: they do not need YopNext to play.",
  "**Can I publish the game on Google Play?** Not directly: Google Play asks for another format, AAB, which YopNext does not make yet. You can share the APK or the web page.",
 ]),

 ("h2", "What next?", "suite"),
 ("ul", [
  "Add an enemy, lives, a second level or music: each idea has its mini card in [The basics with nodes](guide:bases).",
  "Paint real scenery with your finger: [Painting scenery (2D)](guide:pinceau-2d).",
  "Set the speed and the jump of the imp: [The behaviour of an object](guide:comportement).",
  "Open a finished game and see how it works: the **{N:Exemples}** tab, on [the home screen](guide:accueil).",
 ]),
]
