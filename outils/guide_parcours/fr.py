"""Guide « Parcours » (YopNext), langue fr. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Dessiner le chemin des ennemis'
MENU = 'Créer un parcours'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = 'Dans YopNext, dessine au doigt le chemin que suivent les ennemis, une voiture ou un garde : virages, carrefours, pauses. Le nœud « Suivre le parcours » fait le reste.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 309.'
PIED = 'YopNext · Créer un parcours'
BLOCS = [
 ('h2', 'À quoi ça sert', 'but'),
 ('p', 'Des monstres qui avancent vers ton château, un garde qui fait sa ronde, un train sur ses rails : tu dessines un **parcours** au doigt dans la scène, et tes objets le suivent tout seuls. Il est invisible pendant le jeu.'),
 ('h2', '1. Dessiner le chemin', 'dessiner'),
 ('ol', ['Dans une scène 2D, touche **{N:+ Ajouter...}**, puis **{N:Créer un parcours}**.', "Un chemin de 3 points est déjà là. Touche la scène : il continue jusqu'à ton doigt.", 'Glisse un point pour le déplacer, ou un petit **+** pour en ajouter un au milieu.']),
 ('img', 'parcours_1.jpg', "Le chemin arrive avec 3 points : vert le départ, rouge l'arrivée"),
 ('h2', '2. Faire un carrefour', 'carrefour'),
 ('ol', ['Touche un point du chemin : une **flèche bleue** apparaît à côté.', "Tire cette flèche dans le vide : elle crée une deuxième sortie. Tire-la jusqu'à un autre point : elle s'y relie.", 'Le point devient un losange, et la fenêtre demande comment choisir la sortie.']),
 ('ul', ['**{N:Au hasard}** : règle la chance de chaque sortie avec − et +.', '**{N:Chacun son tour}** : le premier prend la sortie 1, le suivant la sortie 2, et ainsi de suite.', "**{N:Selon une variable}** : la variable vaut 1, c'est la sortie 1 ; elle vaut 2, c'est la sortie 2. Pratique pour un aiguillage."]),
 ('img', 'parcours_2.jpg', 'Un carrefour à deux sorties : le losange est le point choisi'),
 ('h2', '3. Régler le chemin', 'regler'),
 ('ul', ["**{N:Attendre ici}** : l'objet s'arrête quelques secondes sur ce point.", '**{N:Départ ici}** : le chemin commence à ce point.', '**{N:Enlever le point}** : ses voisins se rejoignent.', "**{N:Virages arrondis}** : il tourne en douceur au lieu de tourner d'un coup.", '**{N:Voir passer}** : des petits ronds parcourent le chemin, sans lancer le jeu.', '**{N:Fini}** range le parcours. Pour y revenir : touche-le, puis **{N:Modifier le parcours...}** dans la fenêtre **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, avec des virages arrondis'),
 ('h2', '4. Le faire suivre', 'suivre'),
 ('ol', ["Dans les nœuds, ajoute **{N:Suivre le parcours}** après l'événement de ton choix.", "Choisis l'objet, puis le parcours : le premier de la scène est déjà choisi.", "Lance le jeu : l'objet se place sur le départ et part."]),
 ('ul', ["Au bout : **{N:Une fois}** il s'arrête, **{N:En boucle}** il recommence, **{N:Aller-retour}** il revient sur ses pas.", "À plusieurs : **{N:En file}**, **{N:Chacun sa voie}** côte à côte, ou **{N:Ils se dépassent}** quand l'un est plus rapide.", 'Son image : **{N:Image retournée}** quand il va à gauche, ou **{N:Image qui tourne}** pour une voiture vue de dessus.']),
 ('img', 'parcours_4.jpg', "Le nœud : l'objet, le parcours, ce qu'il fait au bout, sa vitesse"),
 ('h2', '5. Quand il arrive', 'arrivee'),
 ('p', "Le nœud **{N:Quand arrive au bout du chemin}** part à chaque arrivée : enlève une vie, puis détruis l'ennemi, par exemple. Pour une vague de monstres, crée des copies avec **{N:Faire apparaître}**, et fais suivre le parcours à chaque copie."),
 ('h2', "6. S'en servir dans une autre scène", 'autre-scene'),
 ('p', "**{N:Fini}** range aussi le parcours dans les fichiers du projet : **{N:Assets...}**, dossier **{N:Parcours}**. Tu peux l'y renommer, le dupliquer ou le supprimer."),
 ('ul', ["Ouvre l'autre scène, puis **{N:Assets...}**, dossier **{N:Parcours}** : choisis-le et touche **{N:Placer}**.", "C'est une **copie** : la changer ne change pas le parcours de la première scène.", '**{N:Modifier}** rouvre le dessin, si ce parcours est dans la scène ouverte.']),
 ('img', 'parcours_5.jpg', 'Le dossier des parcours, avec un petit dessin de chaque chemin'),
 ('h2', 'Bon à savoir', 'savoir'),
 ('ul', ["Un chemin qui revient à son départ tourne sans fin : il n'a pas d'arrivée.", '**{N:Course (en boucle)}** marche sur un chemin qui tourne en rond, sans carrefour.', "Le parcours est un objet de la liste : tu peux le déplacer, l'agrandir ou le dupliquer.", "Seulement dans les scènes 2D. En 3D, garde **{N:Étapes par tag}** : des objets qui portent le même tag servent d'étapes."]),
 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', 'Pour arrêter tes personnages : [la zone à plusieurs points](guide:zone-points). Les autres façons de bouger : [le comportement](guide:comportement).'),
]
