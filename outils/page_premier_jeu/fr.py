"""Page pour débutants « Créer un jeu Android sans programmer », en français. Mise en forme : voir outils/generer_site.py ; photos et jeu : photos.py, projet.json."""
TITRE = "Créer un jeu Android sans programmer : ton premier jeu, étape par étape"
MENU = "Créer ton premier jeu Android"
SOUS_TITRE = "Tutoriel pour débutants · rien à savoir avant · gratuit"
DESCRIPTION = "Crée un vrai petit jeu Android sans écrire de code, directement sur ta tablette ou ton téléphone : un héros qui court et saute, des pièces, un score, puis ton APK."
DEPUIS = "On utilise **YopNext**, un moteur de jeu gratuit qui s'installe sur Android (version 8 ou plus) ou sur un PC Windows. [Télécharger YopNext](accueil:essai)"
PIED = "YopNext · Créer ton premier jeu"
BLOCS = [
 ('img', 'premier_jeu/{langue}/0.jpg', "Le jeu que tu vas créer : un lutin court, saute et attrape 3 pièces"),
 ('p', "Oui, on peut créer un jeu Android **sans savoir programmer** et même **sans ordinateur**. Dans YopNext, tu poses des objets dans une scène, puis tu relies de petites cartes, les **nœuds**, pour dire ce qui se passe : « quand le lutin touche une pièce, la pièce disparaît »."),
 ('p', "À la fin de cette page, tu auras un petit jeu complet, que tu pourras installer sur ton téléphone et donner à tes amis."),

 ('h2', "1. Créer le projet", 'projet'),
 ('ol', [
  "Installe YopNext avec le [bouton de téléchargement](accueil:essai), puis ouvre-le.",
  "Touche **{N:+ Créer un projet...}** et écris le nom de ton jeu.",
  "Garde **2D** et **{N:Paysage (couché)}**, puis touche **{N:Créer}**.",
 ]),
 ('img', 'premier_jeu/{langue}/1.jpg', "Un nouveau projet en 2D"),
 ('p', "Le **cadre jaune** montre ce que verra le joueur. Ton travail s'enregistre tout seul."),

 ('h2', "2. Poser le sol", 'sol'),
 ('ol', [
  "Touche **{N:+ Ajouter...}**, puis **{N:Formes de base}**, **{N:Carré}** et **{N:Ajouter}**.",
  "À droite, dans **{N:Réglages}**, touche la petite **chaîne** à côté de **{N:Largeur, hauteur}** pour l'éteindre : la largeur et la hauteur se règlent alors séparément.",
  "Écris ces nombres : X = `0`, Y = `-4`, largeur = `16`, hauteur = `1`.",
  "Descends un peu dans **{N:Réglages}**, touche **{N:Couleur}** et choisis un vert.",
 ]),
 ('img', 'premier_jeu/{langue}/2.jpg', "Le sol remplit le bas du cadre jaune"),
 ('tip', "Un carré est déjà réglé sur **{N:Solide (ne bouge pas)}** : le héros pourra marcher dessus. Les distances sont en mètres, et le point 0, 0 est au milieu du cadre."),

 ('h2', "3. Ajouter le héros", 'heros'),
 ('ol', [
  "Touche **{N:+ Ajouter...}**, puis **{N:Formes de base}**, **{N:Image}** et **{N:Ajouter}**. Un bandeau s'ouvre en bas.",
  "Dans le menu du bandeau, choisis **{N:Images fournies}**, touche le **{N:Lutin}**, puis ferme le bandeau avec la croix.",
  "Place-le : X = `-5`, Y = `-2.9`.",
  "Descends dans **{N:Réglages}** jusqu'à **{N:Comportement}**. Touche **{N:Tombe (gravité)}** et choisis **{N:Personnage de plateforme}**.",
 ]),
 ('img', 'premier_jeu/{langue}/3.jpg', "Un seul choix, et le lutin sait courir et sauter"),
 ('p', "Touche **{N:▶  Jouer}**, en haut à droite. Les boutons **<**, **>** et **{N:Saut}** sont déjà là : ton lutin court et saute ! Touche **{N:Arrêter}** pour revenir."),
 ('tip', "Tu as tes propres dessins ? Choisis **{N:Mes images}** dans le même menu."),

 ('h2', "4. Ajouter trois pièces", 'pieces'),
 ('ol', [
  "Ajoute une **{N:Pièce}**, de la même façon que le lutin.",
  "Dans la case **{N:Tag}**, tout en haut de **{N:Réglages}**, écris `piece`. Un tag est une étiquette : il dira au jeu que cet objet est une pièce.",
  "Mets sa largeur à `1`, puis place-la : X = `-1`, Y = `-2`.",
  "Touche **{N:Dupliquer}** : la copie a déjà le même tag. Place-la : X = `2`, Y = `-1.5`. Il faudra sauter pour l'avoir.",
  "Touche **{N:Dupliquer}** encore une fois : X = `5`, Y = `-2`.",
 ]),
 ('img', 'premier_jeu/{langue}/4.jpg', "Les trois pièces portent le même tag : piece (la troisième est cachée par la fenêtre, à droite)"),

 ('h2', "5. Afficher le score", 'score'),
 ('p', "Le score est un nombre que le jeu doit retenir. On le range dans une **variable** : une boîte avec un nom."),
 ('ol', [
  "À gauche, touche **{N:Variables...}**, puis **{N:+ Variable}**.",
  "Écris le nom `score`, ne change rien d'autre, et touche **{N:Valider}**. Ferme la fenêtre.",
  "Touche **{N:+ Ajouter...}**, puis **{N:Textes}**, **{N:Texte}** et **{N:Ajouter}**. Place-le en haut : X = `0`, Y = `3.5`.",
  "Dans la case **{N:Le texte}**, écris `Score : {score}`.",
 ]),
 ('tip', "Pendant le jeu, `{score}` est remplacé tout seul par le nombre. Garde bien les accolades { }."),

 ('h2', "6. Ramasser les pièces avec 3 nœuds", 'noeuds'),
 ('p', "C'est ici que d'autres écriraient du code. Toi, tu relies trois cartes. Touche **{N:Nœuds}**, en haut."),
 ('img', 'premier_jeu/{langue}/5.jpg', "« Quand le lutin touche une pièce, détruire la pièce, puis ajouter 1 au score »"),
 ('ol', [
  "Touche le gros **+**, puis **{N:Quand touche un tag}** dans **{N:Événements}**. Sur la carte, choisis **{N:Lutin}** ; touche la case **{N:Tag}**, puis **piece** dans la liste, et ferme avec la croix.",
  "Pose le doigt sur la petite flèche à droite de la carte, tire le fil vers la droite et lâche dans le vide. Le menu s'ouvre : choisis **{N:Objets}**, puis **{N:Détruire}**. Les deux cartes sont déjà reliées !",
  "Sur **{N:Détruire}**, choisis **{N:L'objet concerné}** : c'est la pièce qui vient d'être touchée.",
  "Tire un fil depuis **{N:Détruire}** : **{N:Variables}**, puis **{N:Ajouter à variable}**. Elle ajoute déjà 1 à **score**.",
 ]),
 ('p', "Touche **{N:▶  Jouer}** : les pièces disparaissent et le score monte."),

 ('h2', "7. Afficher « Gagné ! »", 'gagne'),
 ('ol', [
  "Tire un fil depuis **{N:Ajouter à variable}** : **{N:Conditions}**, puis **{N:Si variable}**.",
  "Garde **score** et **{N:est au moins}**, et remplace `0` par `3`.",
  "Tire un fil depuis la sortie **{N:oui}** : **{N:Affichage et sons}**, puis **{N:Afficher}**. Écris `Gagné !` dans la case.",
 ]),
 ('img', 'premier_jeu/{langue}/6.jpg', "Si le score est au moins 3, afficher « Gagné ! »"),

 ('h2', "8. Mettre un ciel bleu", 'ciel'),
 ('p', "Reviens sur **{N:Scène}**, puis touche **{N:Réglages de la scène...}**, l'onglet **{N:Ambiance}**, et **{N:Changer}** à côté de **{N:Fond pendant le jeu}**. Choisis un bleu."),
 ('img', 'premier_jeu/{langue}/8.jpg', "Trois pièces : c'est gagné !"),

 ('h2', "9. Créer l'APK de ton jeu", 'apk'),
 ('p', "Un **APK** est le fichier qui installe un jeu sur Android. YopNext le fabrique directement sur ta tablette ou ton téléphone, sans ordinateur."),
 ('ol', [
  "Touche **{N:Projet}**, puis **{N:Publier le jeu (APK, page web)...}**",
  "Vérifie le nom du jeu et touche **{N:Exporter le jeu en APK (Android)}**. Choisis où ranger le fichier.",
  "Ouvre le fichier pour installer ton jeu. Android demande une autorisation : c'est normal pour un jeu qui ne vient pas du Play Store.",
 ]),
 ('img', 'premier_jeu/{langue}/7.jpg', "Un APK pour Android, ou une page web qui s'ouvre partout"),
 ('tip', "Tu travailles sur PC ? L'APK se fait depuis un appareil Android : [passe ton projet de l'un à l'autre](guide:pc#passer). Le PC, lui, peut créer un jeu Windows (.exe) ou une page web."),

 ('h2', "Questions fréquentes", 'questions'),
 ('ul', [
  "**Est-ce vraiment gratuit ?** Oui, YopNext se télécharge gratuitement et ne contient aucune publicité.",
  "**Faut-il un ordinateur ?** Non. Tout ce tutoriel se fait au doigt, sur une tablette ou un téléphone.",
  "**Peut-on faire un jeu en 3D ?** Oui, avec les mêmes nœuds : au départ, choisis **3D** au lieu de 2D.",
  "**Comment donner mon jeu à un ami ?** Envoie-lui le fichier APK : il n'a pas besoin de YopNext pour jouer.",
  "**Peut-on publier le jeu sur Google Play ?** Pas directement : Google Play demande un autre format, l'AAB, que YopNext ne fabrique pas encore. Tu peux partager l'APK ou la page web.",
 ]),

 ('h2', "Et maintenant ?", 'suite'),
 ('ul', [
  "Ajoute un ennemi, des vies, un deuxième niveau ou de la musique : chaque idée a sa mini fiche dans [Les bases avec les nœuds](guide:bases).",
  "Peins un vrai décor au doigt : [Peindre un décor (2D)](guide:pinceau-2d).",
  "Règle la vitesse et le saut du lutin : [Le comportement d'un objet](guide:comportement).",
  "Ouvre un jeu déjà fait et regarde comment il marche : onglet **{N:Exemples}**, sur [l'écran d'accueil](guide:accueil).",
 ]),
]
