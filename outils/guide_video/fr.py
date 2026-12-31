"""Guide « video » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Mettre une vidéo dans son jeu avec YopNext"
MENU = "La vidéo"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Une intro, une cinématique ou un écran de télé : importer une vidéo dans YopNext, la poser dans la scène et la commander avec les nœuds."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 304. Les captures sont en français."
PIED = "YopNext · La vidéo"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Une intro avant le menu, une scène de film entre deux niveaux, une télé dans un décor : tu poses la vidéo dans une scène 2D comme une image, et des nœuds la commandent."),
 ('h2', "Importer et poser la vidéo", 'importer'),
 ('ol', [
  "Touche **{N:Outils}** → **{N:Assets...}**, puis le dossier **{N:Vidéos}**.",
  "Touche **{N:Importer...}** et choisis ton fichier : MP4 ou WebM, 50 Mo au plus.",
  "Touche la vidéo, puis **{N:Placer}** : elle arrive dans la scène 2D ouverte. Agrandis-la avec ses poignées.",
 ]),
 ('h2', "Les réglages", 'regler'),
 ('img', 'video_1.jpg', "Dans {N:Réglages}, partie {N:Apparence} : les réglages de la vidéo"),
 ('ul', [
  "**{N:Vidéo}** : le fichier à jouer.",
  "**{N:Jouer au démarrage}** : {N:Oui} = elle part toute seule quand la scène commence. {N:Non} = elle attend un nœud.",
  "**{N:En boucle}** : elle recommence sans fin. Bien pour une télé ou un fond animé.",
  "**{N:Volume (%)}** : 0 = sans le son.",
 ]),
 ('tip', "Dans l'éditeur, tu vois un écran sombre avec ▶ : c'est normal, la vidéo joue seulement dans le jeu. Elle garde sa forme : si l'objet n'a pas la même, il y a des bandes noires."),
 ('h2', "Une intro, puis le jeu", 'intro'),
 ('p', "Fais une scène avec seulement la vidéo, assez grande pour remplir le cadre jaune. Laisse **{N:Jouer au démarrage}** sur {N:Oui} et **{N:En boucle}** sur {N:Non}. À la fin, on change de scène :"),
 ('img', 'video/{langue}/intro.png', "Quand la vidéo est finie, le jeu commence"),
 ('p', "Pense à ceux qui l'ont déjà vue : ajoute un petit bouton « Passer »."),
 ('img', 'video/{langue}/passer.png', "Un bouton pour passer l'intro"),
 ('img', 'video_2.jpg', "Dans le jeu : la vidéo remplit l'écran"),
 ('h2', "Commander la vidéo avec les nœuds", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Un bouton pour jouer, un bouton pour la pause"),
 ('ul', [
  "**{N:Jouer la vidéo}** : {N:Là où elle en était}, ou {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}** : l'image reste, le son se tait.",
  "**{N:Arrêter la vidéo}** : pause, et retour au début.",
  "**{N:Quand la vidéo est finie}** : lance la suite. Une vidéo en boucle ne finit jamais.",
 ]),
 ('h2', "Bon à savoir", 'savoir'),
 ('ul', [
  "La vidéo se pose dans une scène 2D. Pour la montrer pendant un jeu 3D, mets-la dans un [HUD](guide:interface#hud).",
  "Elle marche sur Android et dans un jeu web. **Sur PC (Windows), elle ne se joue pas encore.**",
  "Quatre vidéos peuvent jouer en même temps, pas plus.",
  "Une vidéo alourdit ton jeu de tout son poids. 1280 × 720 suffit largement.",
 ]),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**L'écran reste noir** : l'appareil ne sait pas lire ce fichier. Convertis-le en MP4 (H.264), en 1280 × 720.",
  "**Le fichier est refusé** : il dépasse 50 Mo, ou ce n'est ni un MP4 ni un WebM. Un .mov ou un .avi doit être converti.",
  "**Pas de son dans un jeu web** : le navigateur attend que le joueur touche l'écran une première fois.",
  "**Rien ne se passe à la fin** : **{N:En boucle}** est sur {N:Oui}.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre « Essai vidéo » : quatre boutons montrent chaque nœud. Lis aussi [Le mode Novel](guide:novel) pour raconter une histoire entre deux vidéos."),
]
