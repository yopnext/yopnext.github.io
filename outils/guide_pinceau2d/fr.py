"""Guide « Peindre un décor (2D) » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Peindre un décor en 2D dans YopNext : pinceau, rectangle et gomme"
MENU = "Peindre un décor (2D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Peins le décor de ton jeu 2D au doigt dans YopNext : pinceau, rectangle et gomme, case par case. Chaque image peut être un simple décor, un sol solide ou un objet à ramasser."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 328."
PIED = "YopNext · Peindre un décor (2D)"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Au lieu de poser les images une par une, tu les peins au doigt : un sol, un mur ou une rangée de pièces d'un seul geste. Et tu choisis ce que le héros peut traverser ou non."),

 ('h2', "Ouvrir le pinceau", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "Le bandeau en bas : les outils, puis tes images"),
 ('ol', [
  "Dans une scène 2D, touche **{N:+ Ajouter...}**, puis **{N:Outils}**, **{N:Pinceau de décor}** et **{N:Ajouter}**.",
  "La grille s'allume et un bandeau s'ouvre en bas de l'écran.",
  "Touche une image. Pour en ajouter une nouvelle, touche la première case du bandeau.",
 ]),
 ('tip', "Autre chemin : la fenêtre de la grille a un bouton **{N:Peindre avec cette grille...}**. Pour choisir la taille des cases, lis [La grille aimantée (2D)](guide:grille-2d)."),

 ('h2', "Peindre, remplir, effacer", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "Le mur de pierre se dessine pendant le geste, avec sa taille en cases"),
 ('ul', [
  "**{N:Pinceau}** : touche une case, ou glisse le doigt pour en remplir plusieurs.",
  "**{N:Rectangle}** : glisse d'un coin à l'autre, tout l'intérieur se remplit.",
  "**{N:Gomme}** : glisse sur ce qui est peint pour l'enlever. Ce que tu as posé autrement ne risque rien.",
  "**−** et **+** : une grande image, comme un arbre, peut prendre plusieurs cases.",
 ]),
 ('tip', "Glisse avec deux doigts pour déplacer la vue, et touche ↶ pour annuler le dernier geste."),

 ('h2', "Décor, solide ou objet ?", 'choix'),
 ('p', "Avant de peindre, choisis ce que fera l'image :"),
 ('ul', [
  "**{N:Décor}** : le héros passe devant, rien ne le bloque. Pour un arbre, un buisson, une fleur.",
  "**{N:Solide}** : le héros marche dessus et s'y cogne. Pour un sol ou un mur.",
  "**{N:Objet}** : chaque case devient un vrai objet, pour une pièce à ramasser ou un ennemi. Règle bien le premier (son tag, son comportement) : les suivants sont ses copies.",
 ]),
 ('att', "**Attention : ce que tu peins en {N:Objet} ne va PAS dans le calque.** Tout est expliqué dans [Les calques](guide:pinceau-2d#calques)."),
 ('p', "Quand le bandeau est ouvert, le solide est entouré en orange et les objets en violet. Ces couleurs ne se voient jamais pendant le jeu. Chaque image garde son choix."),
 ('tip', "**Ce choix compte pour les prochaines images que tu vas peindre.** Si tu fais passer la brique de **{N:Décor}** à **{N:Solide}**, les briques déjà peintes ne changent pas : ce sont les nouvelles qui seront solides. Pour les anciennes, lis [Changer ce qui est déjà peint](guide:pinceau-2d#changer)."),

 ('h2', "Changer ce qui est déjà peint", 'changer'),
 ('img', 'pinceau2d_3.jpg', "La première brique est devenue du décor, les deux autres restent solides"),
 ('ol', [
  "Touche l'image dans le bandeau, puis **{N:Décor}**, **{N:Solide}** ou **{N:Objet}**. Rien ne change encore dans la scène.",
  "Passe le doigt sur les pièces à changer : elles seules changent.",
  "Ou touche **{N:Tout changer (%1)}** : toutes les pièces de cette image changent. Le nombre dit combien.",
 ]),
 ('tip', "Regarde le contour orange : s'il disparaît, le héros peut maintenant traverser la pièce."),

 ('h2', "Peindre avec une planche d'images", 'planche'),
 ('p', "Une planche est une grande image remplie de petits dessins : des sols, des arbres, des maisons. YopNext la découpe tout seul."),
 ('img', 'pinceau2d_4.jpg', "L'arbre est pris en entier dans la planche, puis peint sur les briques"),
 ('ol', [
  "Touche la case **{N:Planche}** du bandeau, puis choisis ton image. Tu peux aussi en importer une.",
  "La planche s'ouvre à côté de la scène, ou au-dessus du bandeau si tu tiens l'écran debout. Touche un dessin : il est pris en entier, même s'il occupe plusieurs carreaux.",
  "Peins tout de suite dans la scène. La planche reste ouverte tant que tu ne touches pas sa croix.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Une zone de trois carreaux prise d'un seul geste, puis peinte d'un seul toucher"),
 ('ul', [
  "**Glisse sur la planche** : toute la zone est prise, comme une seule grande image.",
  "**{N:Carreau}** : si la découpe tombe mal, change la taille avec − et +. **{N:Écart}** sert quand il y a un espace vide entre les dessins.",
  "**{N:Garder dans le bandeau}** : le dessin choisi est rangé dans le bandeau, pour le retrouver planche fermée. **{N:Enlever du bandeau}** le retire.",
 ]),
 ('tip', "Un carreau plein, comme la terre, est **{N:Solide}** au départ ; un arbre ou une fleur est **{N:Décor}**. Tu peux choisir autre chose avant de peindre."),

 ('h2', "Les calques : devant ou derrière", 'calques'),
 ('p', "Un calque est comme une feuille transparente : tu peins le fond sur l'une, le sol sur une autre. Le pinceau, le rectangle et la gomme n'agissent que dans le calque choisi, sans abîmer les autres."),
 ('att', "**CE QUE TU PEINS EN {N:Objet} NE VA PAS DANS LE CALQUE.** Certaines images, comme la balle ou la marguerite, se mettent toutes seules sur **{N:Objet}**. Pour peindre dans le calque, touche d'abord **{N:Décor}** ou **{N:Solide}**."),
 ('img', 'pinceau2d_7.jpg', "Peinte en « Objet », la marguerite est posée à part : elle n'est pas dans le calque « Sol », et le message le dit"),
 ('img', 'pinceau2d_6.jpg', "La fenêtre « Calques » : ce qui est en haut de la liste passe devant, et le nom du héros montre sa place"),
 ('ol', [
  "Dans le bandeau, touche le bouton orange **{N:Calque : %1}** : la liste s'ouvre.",
  "Touche le nom d'un calque pour peindre dedans. Son nom s'affiche dans le bandeau.",
  "Pour en ajouter un, touche **+** à côté du bouton orange, ou **+ {N:Calque}** en bas de la liste.",
 ]),
 ('ul', [
  "**L'œil** : cache le calque pendant que tu peins. Dans le jeu, on le voit quand même.",
  "**Le cadenas** : protège le calque, le pinceau et la gomme n'y touchent plus.",
  "**▲ et ▼** : passe le calque devant ou derrière, même par rapport au héros.",
  "**Le crayon** : change son nom.",
  "**La corbeille** : supprime le calque et tout ce qui est peint dedans. ↶ le ramène.",
 ]),
 ('tip', "La fenêtre **{N:Calques}** se déplace par son titre et s'agrandit par ses bords. **−** la réduit, et elle retrouve sa place la prochaine fois."),
 ('tip', "Peindre sur une image du même calque la remplace. Pour poser une fleur devant un mur sans l'effacer, peins-la dans un autre calque."),
 ('tip', "Pour déplacer tout un calque, ferme le bandeau, touche son nom dans la liste des objets de la scène, puis fais-le glisser."),

 ('h2', "Ranger le bandeau", 'bandeau'),
 ('ul', [
  "**Les quatre flèches, à gauche** : glisse-les pour déplacer le bandeau. Un simple toucher l'envoie en haut ou en bas de l'écran.",
  "**La flèche en diagonale, à droite** : tire-la pour agrandir le bandeau et voir plus d'images. Un simple toucher marche aussi.",
  "**Le triangle** : il se replie, pour mieux voir la scène.",
  "**La croix** : il se ferme. Pour continuer plus tard, touche ton **{N:Décor peint}** dans la scène, puis **{N:Peindre...}** dans ses réglages.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Mon dessin n'est pas dans le calque** : il est peint en **{N:Objet}**. Choisis **{N:Décor}** ou **{N:Solide}**, puis peins de nouveau.",
  "**Rien ne se peint** : le calque choisi est caché ou protégé. Ouvre la liste, puis touche son œil ou son cadenas.",
  "**Le héros traverse le sol** : il n'est pas entouré en orange. Choisis son image, touche **{N:Solide}**, puis **{N:Tout changer (%1)}**.",
  "**Le héros se cogne à un arbre** : c'est l'inverse, choisis **{N:Décor}** pour cet arbre.",
  "**Le doigt déplace la vue au lieu de peindre** : aucun outil n'est allumé. Touche **{N:Pinceau}**.",
  "**Je ne peux pas ramasser une pièce** : elle est peinte en décor. Choisis **{N:Objet}**, puis utilise le nœud **{N:Quand se touchent}**.",
 ]),
 ('p', "En 3D, la grille a son propre pinceau : lis [Construire avec la grille (3D)](guide:grille)."),
]
