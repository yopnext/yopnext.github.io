"""Guide « Peindre un décor (2D) » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Peindre un décor en 2D dans YopNext : pinceau, rectangle et gomme"
MENU = "Peindre un décor (2D)"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Peins le décor de ton jeu 2D au doigt dans YopNext : pinceau, rectangle et gomme, case par case. Chaque image peut être un simple décor, un sol solide ou un objet à ramasser."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 315."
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
  "La planche s'ouvre à côté de la scène, ou au-dessus du bandeau si tu tiens l'écran debout. Touche un dessin : il est pris en entier, même s'il occupe plusieurs carreaux, et rangé dans le bandeau.",
  "Peins tout de suite dans la scène. La planche reste ouverte tant que tu ne touches pas sa croix.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Un seul geste sur trois dessins : trois nouvelles images dans le bandeau"),
 ('ul', [
  "**Glisse sur plusieurs dessins** : chacun devient une image du bandeau. Pour en faire une seule grande image, touche **{N:En un seul bloc}**.",
  "**{N:Carreau}** : si la découpe tombe mal, change la taille avec − et +. **{N:Écart}** sert quand il y a un espace vide entre les dessins.",
  "**{N:Enlever du bandeau}** : le dessin choisi quitte le bandeau.",
 ]),
 ('tip', "Un carreau plein, comme la terre, est **{N:Solide}** au départ ; un arbre ou une fleur est **{N:Décor}**. Tu peux choisir autre chose avant de peindre."),

 ('h2', "Ranger le bandeau", 'bandeau'),
 ('ul', [
  "**Les quatre flèches, à gauche** : glisse-les pour déplacer le bandeau. Un simple toucher l'envoie en haut ou en bas de l'écran.",
  "**La flèche en diagonale, à droite** : tire-la pour agrandir le bandeau et voir plus d'images. Un simple toucher marche aussi.",
  "**Le triangle** : il se replie, pour mieux voir la scène.",
  "**La croix** : il se ferme. Pour continuer plus tard, touche ton **{N:Décor peint}** dans la scène, puis **{N:Peindre...}** dans ses réglages.",
 ]),

 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Le héros traverse le sol** : il n'est pas entouré en orange. Choisis son image, touche **{N:Solide}**, puis **{N:Tout changer (%1)}**.",
  "**Le héros se cogne à un arbre** : c'est l'inverse, choisis **{N:Décor}** pour cet arbre.",
  "**Le doigt déplace la vue au lieu de peindre** : aucun outil n'est allumé. Touche **{N:Pinceau}**.",
  "**Je ne peux pas ramasser une pièce** : elle est peinte en décor. Choisis **{N:Objet}**, puis utilise le nœud **{N:Quand se touchent}**.",
 ]),
 ('p', "En 3D, la grille a son propre pinceau : lis [Construire avec la grille (3D)](guide:grille)."),
]
