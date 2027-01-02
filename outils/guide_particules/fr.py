"""Guide « Créer ses effets de particules » de YopNext, en français.
Mise en forme : **gras**, `code`, [texte](guide:autre_guide), {N:nom français d'un bouton de YopNext} (traduit tout seul)."""
TITRE = "Créer ses effets de particules"
MENU = "Effets de particules"
SOUS_TITRE = "Guide · feu, neige, étincelles, magie… en 2D et en 3D"
DESCRIPTION = "Avec l'outil Particules de YopNext, on fabrique ses propres effets sans rien écrire : on part d'un modèle (feu, fumée, neige, explosion…), on le règle avec des curseurs en regardant le résultat en direct, puis on le pose dans la scène ou on le lance avec un nœud. En 2D comme en 3D."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 247 (l'outil existe depuis la version 235, la 3D depuis la version 243). Les captures sont en français."
PIED = "YopNext · créer ses effets de particules"
BLOCS = [
 ('h2', "C'est quoi, des particules ?", 'quoi'),
 ('p', "Un effet de particules, c'est **une petite image répétée des dizaines de fois**, qui bouge, grossit, change de couleur puis disparaît. Avec une image de flamme qui monte, on obtient un feu. Avec un flocon qui tombe, de la neige. Avec une étoile qui part dans tous les sens, une explosion de magie."),
 ('p', "Dans YopNext, tu fabriques tes effets dans un outil à part, **sans rien écrire** : tu bouges des curseurs et tu vois tout de suite le résultat."),

 ('h2', "1. Ouvrir l'outil", 'ouvrir'),
 ('ol', [
  "Ouvre un projet, puis touche **{N:Outils}** dans la barre du haut.",
  "Touche **{N:Particules...}** : la fenêtre **{N:Particules}** s'ouvre.",
 ]),
 ('img', 'particules_1.jpg', "La fenêtre {N:Particules} : les modèles à gauche, l'aperçu au milieu, les réglages à droite"),
 ('ul', [
  "**À gauche**, les **{N:Modèles}** et, dessous, **{N:Mes effets}** (ceux que tu as déjà enregistrés).",
  "**Au milieu**, l'**{N:Aperçu en direct}** : ton effet vit sous tes yeux.",
  '**À droite**, les réglages, sur trois pages : **{N:Mouvement}**, **{N:Apparence}** et **{N:Allure}**.',
 ]),
 ('tip', "Sur un téléphone tenu debout, les mêmes éléments sont rangés les uns sous les autres : l'aperçu en haut, les modèles et les réglages en dessous."),

 ('h2', "2. Partir d'un modèle", 'modeles'),
 ('p', "Il y a **14 modèles**. Chaque bouton montre son effet **en petit, qui bouge** : on voit ce qu'on choisit avant de toucher."),
 ('ul', [
  "Des effets **qui durent** : {N:Feu}, {N:Fumée}, {N:Étincelles}, {N:Magie}, {N:Neige}, {N:Bulles}, {N:Pluie}, {N:Cœurs}, {N:Fumée noire}, {N:Comète}.",
  "Des effets **d'un seul souffle** : {N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}.",
 ]),
 ('p', "Touche un modèle : l'aperçu le montre tout de suite. Tu peux le garder tel quel ou le transformer complètement."),

 ('h2', "3. Régler le mouvement", 'mouvement'),
 ('p', "Sur la page **{N:Mouvement}**, chaque ligne a un curseur et deux boutons **–** et **+** pour régler finement :"),
 ('ul', [
  "**{N:Quantité}** : peu ou beaucoup de particules.",
  "**{N:Vitesse}** : elles partent doucement ou très vite.",
  "**{N:Direction}** : vers le haut, le bas, la gauche, la droite…",
  "**{N:Étalement}** : un jet bien serré, ou un éventail, ou dans tous les sens (360°).",
  "**{N:Durée de vie}** : le temps qu'une particule reste visible.",
  "**{N:Poids}** : les particules retombent (comme des étincelles) ou montent (comme de la fumée).",
  "**{N:Zone de départ}** : elles naissent toutes au même point, ou dans une large zone (pour de la pluie sur tout l'écran, par exemple).",
 ]),
 ('tip', "Sous l'aperçu : **{N:Sans arrêt}** montre un effet qui dure, **{N:Une salve}** montre un seul souffle, **{N:Rejouer}** le relance, et **{N:Fond}** change la couleur du fond pour bien voir un effet clair ou sombre."),

 ('h2', "4. Régler l'apparence", 'apparence'),
 ('img', 'particules_2.jpg', "La page {N:Apparence} : l'image, les tailles, l'opacité, les couleurs"),
 ('ul', [
  "**{N:Choisir une image...}** : l'image qui est répétée (voir l'étape suivante).",
  "**{N:Taille au départ}** et **{N:Taille à la fin}** : une flamme naît grande et finit petite ; une fumée fait le contraire.",
  "**{N:Opacité}** : des particules bien visibles ou presque transparentes.",
  "**{N:Couleur au départ}** et **{N:Couleur à la fin}** : chaque particule passe de l'une à l'autre pendant sa vie (jaune puis rouge pour un feu).",
  "**{N:Lumineux}** : les particules s'additionnent et brillent, parfait pour le feu et la magie. À éteindre pour de la fumée ou de la poussière.",
  "**{N:Tourne}** : chaque particule tourne sur elle-même.",
  "**{N:Couleurs au hasard}** : chaque particule prend une couleur différente, comme des confettis.",
 ]),

 ('h2', "5. Choisir l'image des particules", 'image'),
 ('p', "Touche **{N:Choisir une image...}**. Un menu, tout en haut, dit d'où viennent les images montrées :"),
 ('ul', [
  "**{N:Images fournies avec YopNext (libres de droits)}** : quelques formes simples et 34 images déjà dans YopNext.",
  "**Un thème d'un module installé** : par exemple le module **Particules** (50 images : feuilles, flocons, gouttes, étoiles, éclats de lumière, cœurs, notes…), rangé en quatre thèmes.",
  "**{N:Plus d'images (Modules)...}** : t'emmène à l'onglet **{N:Modules}** de la page d'accueil pour en installer d'autres. Enregistre ton effet avant.",
 ]),
 ('img', 'particules_3.jpg', '{N:Choisir une image...} : {N:Images fournies avec YopNext (libres de droits)}'),
 ('p', "Tout en bas, **{N:Mes images}** propose les images de ton projet, et **{N:Importer...}** va en chercher une sur ton appareil."),
 ('tip', "Les images blanches sont les plus pratiques : elles prennent exactement la couleur que tu choisis. Une image déjà colorée garde ses couleurs, mélangées à celles de l'effet."),
 ('p', "L'image choisie est **recopiée dans ton effet** : tu peux ensuite supprimer le module ou l'image du projet, l'effet continue de marcher."),

 ('h2', "6. Changer l'allure : une fumée qui se déchire", 'allure'),
 ('p', "La page **{N:Allure}** (à partir de la version 323) change la façon dont les particules vivent. C'est elle qui fait une belle fumée de moteur."),
 ('img', 'particules_5.jpg', 'Le modèle {N:Fumée noire} et la page {N:Allure}'),
 ('ul', [
  "**{N:Étirer}** : chaque particule s'allonge dans le sens où elle avance, comme la flamme d'un réacteur.",
  "**{N:Turbulence}** : les particules tourbillonnent. Plus tu montes, plus c'est agité.",
  '**{N:Se déchire}** : au lieu de pâlir doucement, les particules partent en lambeaux.',
 ]),
 ('p', "Deux modèles s'en servent déjà, pour un objet qui avance : **{N:Fumée noire}** et **{N:Comète}**."),
 ('tip', "Sous l'aperçu, **{N:Bouger}** fait tourner l'effet en rond : on voit la traînée qu'il laisse."),

 ('h2', "7. Enregistrer et poser dans la scène", 'enregistrer'),
 ('ol', [
  "Écris un nom dans la case en haut à gauche (par exemple « Feu de camp »).",
  "Touche **{N:Enregistrer}** : l'effet apparaît dans **{N:Mes effets}**.",
  "Touche **{N:Poser dans la scène}** : un objet **{N:Particules}** qui porte ton effet est ajouté à la scène. Déplace-le où tu veux.",
 ]),
 ('p', "**{N:Nouveau}** repart d'un effet neuf ; **{N:Supprimer}** enlève de la liste l'effet choisi (il faut toucher deux fois, pour éviter les accidents)."),
 ('p', "Plus tard, pour changer un effet déjà posé : touche l'objet dans la scène puis, dans l'Inspecteur, la ligne **{N:Effet}** permet d'en choisir un autre et **{N:Régler cet effet...}** rouvre l'outil sur celui-ci. Après **{N:Enregistrer}**, l'objet de la scène prend les nouveaux réglages."),

 ('h2', "8. Lancer un effet avec des nœuds", 'noeuds'),
 ('p', "Un objet posé dans la scène joue son effet tout le temps. Pour un effet qui arrive **à un moment précis**, on utilise deux nœuds. Tes effets y sont proposés dans la liste, à côté de ceux de YopNext."),
 ('ul', [
  "**{N:Particules}** : allume un effet qui dure sur un objet (une torche qui s'enflamme, un moteur de fusée).",
  "**{N:Salve de particules}** : lance un seul souffle à l'endroit de l'objet (une explosion, des étoiles quand on ramasse une pièce).",
 ]),
 ('p', "Exemple : des étoiles quand le héros ramasse une pièce."),
 ('ol', [
  "Dans l'outil, choisis le modèle {N:Étoiles}, règle-le, donne-lui un nom et touche **{N:Enregistrer}**.",
  "Ouvre les nœuds de la pièce.",
  "Après l'événement qui se déclenche quand le héros touche la pièce, ajoute le nœud **{N:Salve de particules}**.",
  "Dans le réglage du nœud, choisis ton effet dans la liste.",
 ]),
 ('tip', "Un effet d'un seul souffle ({N:Explosion}, {N:Confettis}, {N:Poussière}, {N:Étoiles}) va avec **{N:Salve de particules}**. Un effet qui dure ({N:Feu}, {N:Neige}, {N:Pluie}…) va avec l'objet ou le nœud **{N:Particules}**."),

 ('h2', "9. Et en 3D ?", 'trois-d'),
 ('p', "C'est **le même outil**. Quand ta scène est en 3D, l'aperçu est en 3D : glisse le doigt dessus pour **tourner autour de l'effet**."),
 ('img', 'particules_4.jpg', "Le même outil dans une scène 3D : on tourne autour de l'effet avec le doigt"),
 ('p', "Deux réglages s'ajoutent sur la page **{N:Mouvement}** :"),
 ('ul', [
  "**{N:Avant / arrière}** : les particules partent aussi vers l'avant ou vers l'arrière, plus seulement de côté et vers le haut.",
  "La forme de la zone de départ : **{N:Zone de départ : un disque au sol}** (pour de la pluie ou de la neige qui tombe sur un terrain) ou **{N:Zone de départ : une boule}** (pour une explosion).",
 ]),
 ('p', "Sur la page **{N:Allure}**, un bouton en plus : **{N:Reste derrière l'objet}** laisse une vraie traînée sur le chemin, **{N:Suit l'objet}** garde les particules autour de lui. Touche-le pour passer de l'un à l'autre. Un effet enregistré avant la version 323 suit l'objet, comme avant."),
 ('img', 'particules_6.jpg', "En 3D, la fumée reste derrière l'objet qui avance"),
 ('p', "Un effet enregistré sert **dans les deux mondes** : tu peux le poser dans une scène 2D comme dans une scène 3D."),

 ('h2', "Quelques conseils", 'conseils'),
 ('ul', [
  "**Reste léger.** Sur un petit téléphone, trop de particules à la fois ralentit le jeu. Baisse d'abord la **{N:Quantité}**, puis la **{N:Durée de vie}** : souvent, on ne voit pas la différence.",
  "**Une grosse fumée noire** demande beaucoup de travail à l'appareil. Si le jeu ralentit, baisse la **{N:Quantité}** ou la **{N:Taille à la fin}**.",
  "**Un feu réussi** : {N:Lumineux} allumé, jaune au départ, rouge à la fin, grand au départ, petit à la fin.",
  "**Une fumée réussie** : {N:Lumineux} éteint, gris, petite au départ, grande à la fin, peu d'opacité.",
  "**Pluie et neige** : une grande {N:Zone de départ}, une direction vers le bas, et pose l'effet au-dessus de l'écran.",
  "**↶** et **↷** reviennent en arrière ou refont, autant de fois qu'il faut (à partir de la version 259).",
 ]),

 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Tes effets peuvent aussi habiller une histoire : lis [Le mode Novel](guide:novel). Et pour donner vie à un personnage, [Portrait animé](guide:portrait). Pour un vaisseau avec sa fumée noire, lis [Une onde de choc](guide:onde#vaisseau)."),
]
