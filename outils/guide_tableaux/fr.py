"""Guide « tableaux » (YopNext), langue : fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Les tableaux de données dans YopNext"
MENU = "Tableaux de données"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Ranger les monstres, les armes ou les prix d'une boutique dans un tableau, puis s'en servir dans le jeu avec les nœuds de YopNext."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 304. Les captures sont en français."
PIED = "YopNext · Tableaux de données"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Un tableau garde des informations rangées : une ligne par monstre, une colonne par caractéristique (vie, attaque...). Tu changes un chiffre à un seul endroit, et tout le jeu suit. Très pratique pour des ennemis, des armes, une boutique ou un quiz."),
 ('img', 'tableaux_1.jpg', "L'exemple « Monstres » de YopNext : 5 monstres, 7 colonnes"),
 ('h2', "Créer un tableau", 'creer'),
 ('ol', [
  "Touche **{N:Outils}** → **{N:Tableaux de données...}**, puis **{N:+ Nouveau tableau}**. Pour t'entraîner, touche plutôt **{N:Créer l'exemple « Monstres »}**.",
  "Touche le **+** en haut à droite pour ajouter une colonne. Donne-lui un nom et une sorte : **{N:Texte}**, **{N:Nombre}** ou **{N:Oui / Non}**.",
  "Touche **{N:+ Ajouter une ligne}**, en bas, pour chaque monstre ou objet.",
  "Touche une case pour écrire dedans, puis **{N:Terminé}** quand tout est rempli.",
 ]),
 ('img', 'tableaux_2.jpg', "Toucher le nom d'une colonne : on change son nom et sa sorte, ou on la supprime"),
 ('tip', "Touche le nom d'une ligne pour la copier, la monter, la descendre ou la supprimer."),
 ('h2', "Donner à un monstre ses valeurs", 'remplir'),
 ('p', "Le plus simple : un nœud remplit toutes les variables de l'objet d'un coup."),
 ('ol', [
  "Choisis ton monstre et donne-lui des variables d'objet qui portent **le même nom que les colonnes** : « vie », « attaque ». Tout est expliqué dans [Les variables](guide:variables).",
  "Pose le nœud **{N:Remplir depuis le tableau}** : choisis le monstre, le tableau, et écris le nom de la ligne.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "Le monstre prend la vie et l'attaque de l'Orc : 30 et 6"),
 ('tip', "Les majuscules et les accents ne comptent pas : la colonne « Défense » remplit la variable « defense »."),
 ('h2', "Un monstre au hasard", 'hasard'),
 ('p', "Au lieu du nom, la ligne accepte un numéro : 1 est la première. Touche le losange vert de **{N:Ligne}** et branche **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Avec 3 lignes dans le tableau : un nombre de 1 à 3"),
 ('h2', "Lire une seule case", 'lire'),
 ('p', "Le nœud vert **{N:Case du tableau}** donne une case : écris la ligne et la colonne. Il se branche sur n'importe quelle case d'un autre nœud."),
 ('img', 'tableaux/{langue}/lire.png', "La variable « prix » prend le prix de l'épée : 50"),
 ('h2', "Afficher tout le tableau : une boutique", 'liste'),
 ('p', "Le nœud **{N:Pour chaque ligne}** refait la même chose pour chaque ligne. Il te faut le tableau « Boutique » (Nom, prix) et un objet {N:Texte} nommé « ligne », posé hors de l'écran : c'est le modèle."),
 ('img', 'tableaux_3.jpg', "Le résultat dans le jeu : une ligne de texte par article"),
 ('img', 'tableaux/{langue}/boutique.png', "La recette complète"),
 ('ol', [
  "**{N:Pour chaque ligne}** : la sortie du haut repart une fois par article.",
  "**{N:Créer une copie à}** : une copie du texte. **{N:Numéro en cours}** × -1 la pose 1 mètre plus bas à chaque fois.",
  "**{N:Modifier le texte}** de **{N:L'objet concerné}** (la copie) : **{N:Élément en cours}** donne le nom de la ligne, « Épée ».",
  "**{N:Ajouter au texte}** : **{N:Case du tableau}** ajoute son prix.",
 ]),
 ('tip', "Ajoute un article dans le tableau : il apparaît dans la boutique, sans toucher aux nœuds."),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**Le monstre garde ses anciennes valeurs** : la variable n'a pas le même nom que la colonne, ou c'est une variable du jeu. Il faut une variable **de l'objet**.",
  "**Il ne se passe rien, ou c'est vide** : le nom de la ligne n'est pas écrit comme dans le tableau. Attention aux espaces.",
  "**Toutes les lignes sont au même endroit** : branche bien le calcul sur **Y**, pas sur X.",
  "**Je veux changer une case pendant le jeu** : un tableau ne change pas pendant une partie. Copie la valeur dans une variable, et change la variable.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre « Le bestiaire » : cinq monstres sortent d'un tableau, avec leur couleur, leur taille et leur cri. Lis aussi [Les variables](guide:variables)."),
]
