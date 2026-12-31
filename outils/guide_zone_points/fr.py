"""Guide « Zone à plusieurs points » (YopNext), langue fr. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Dessiner une zone à plusieurs points'
MENU = 'Zone à plusieurs points'
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Dans YopNext, dessine au doigt un mur invisible, le bord d'un lac ou le tour de ton niveau : interdit d'entrer, interdit de sortir, ou simple détection. Et un bouton montre tout ce qui bloque dans la scène."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 307."
PIED = 'YopNext · Zone à plusieurs points'
BLOCS = [
 ('h2', 'À quoi ça sert', 'but'),
 ('p', "Un mur invisible, le bord d'un lac, une falaise, le tour de tout ton niveau : la **zone à plusieurs points** se dessine au doigt, directement dans la scène, avec la forme que tu veux. Elle est invisible pendant le jeu."),
 ('h2', '1. Dessiner la zone', 'dessiner'),
 ('ol', ['Dans une scène 2D, touche **{N:+ Ajouter...}**, puis **{N:Zone à plusieurs points}**.', "Un rectangle à 4 points apparaît au milieu de l'écran : glisse ses points pour lui donner ta forme.", 'Tu préfères partir de zéro ? Touche **{N:Tout effacer}**, puis la scène : chaque doigt posé met un point, et toucher le premier point ferme le contour.']),
 ('img', 'zone_points_0.jpg', 'La zone arrive en rectangle : il reste à déplacer ses points'),
 ('tip', 'Avec deux doigts, tu déplaces la vue sans poser de point.'),
 ('h2', "2. Choisir ce qu'elle fait", 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (rouge) : personne ne peut entrer dedans. Pour un mur, un rocher, un lac.", "**{N:Interdit de sortir}** (bleu) : ce qui est dedans ne peut plus en sortir. Pour le tour d'un niveau ou d'une arène.", '**{N:Ne bloque pas}** (vert) : on la traverse, mais elle sait quand on la touche.']),
 ('img', 'zone_points_3.jpg', "{N:Interdit de sortir} : l'ombre est du côté où l'on ne peut pas aller"),
 ('h2', '3. Changer la forme', 'changer'),
 ('ul', ['Glisse un point pour le déplacer.', 'Glisse un petit **+** pour ajouter un point à cet endroit.', 'Touche un point (il devient blanc), puis **{N:Enlever le point}**.', "Une erreur ? Les flèches **↶** et **↷**, en haut de l'écran.", '**{N:Fini}** range la zone. Pour y revenir : touche-la, puis **{N:Modifier les points...}** dans la fenêtre **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', "Les petits + ajoutent un point ; le point blanc est celui qu'on vient de toucher"),
 ('att', "Si le contour se croise, YopNext te prévient en orange : tant qu'il se croise, la zone ne bloque rien."),
 ('h2', '4. Réagir quand on la touche', 'noeuds'),
 ('p', 'Le nœud **{N:Quand se touchent}** marche avec les trois sortes : choisis ton héros et la zone. Avec **{N:Interdit de sortir}**, il se déclenche quand le héros arrive contre le bord.'),
 ('h2', '5. Voir ce qui bloque', 'voir'),
 ('p', "Ton héros s'arrête sans raison ? Dans la barre du haut, touche le bouton au petit mur de briques : tout ce qui arrête les personnages est entouré de rouge, même ce qui est invisible ou transparent. Touche-le de nouveau pour l'éteindre."),
 ('img', 'zone_points_4.jpg', 'En rouge : tout ce qui est solide dans la scène'),
 ('h2', 'Bon à savoir', 'savoir'),
 ('ul', ["La zone est un objet de la liste : tu peux la déplacer, l'agrandir, la tourner, la dupliquer.", "Pour la choisir au doigt, touche son dessin : l'intérieur, ou le bord pour **{N:Interdit de sortir}**.", 'Seulement dans les scènes 2D.']),
 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', "Pour la forme d'une seule image, règle plutôt sa [zone de contact](guide:zone). Les façons de bouger : [le comportement](guide:comportement)."),
]
