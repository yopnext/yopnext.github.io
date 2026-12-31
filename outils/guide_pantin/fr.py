"""Guide « Le pantin physique » (YopNext), langue fr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Le pantin physique"
MENU = "Pantin physique"
SOUS_TITRE = "Guide · avec des captures"
DESCRIPTION = "Relier des images entre elles dans YopNext pour faire un buggy, une grue, un pont ou une poupée de chiffon : roues, ressorts, cordes, moteurs, essai au doigt et nœuds."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Pour YopNext, à partir de la version 302."
PIED = "YopNext · Pantin physique"
BLOCS = [
 ('h2', "À quoi ça sert", 'but'),
 ('p', "Un pantin physique est fait de plusieurs images reliées entre elles. Elles tombent, roulent et se balancent pour de vrai. Tu peux faire un buggy, une grue, un pont, une poupée de chiffon... C'est pour les scènes 2D."),
 ('img', 'pantin_1.jpg', "L'outil Pantin : les pièces à gauche, les liaisons en bas, les réglages à droite"),
 ('tip', "Pour un personnage que tu animes toi-même (marcher, saluer), choisis plutôt **{N:Animé}**."),
 ('h2', "1. Ajouter les pièces", 'pieces'),
 ('ol', [
  "Touche **{N:Outils}**, puis **{N:Pantin...}** En haut à gauche, choisis **{N:Physique}**.",
  "Touche **{N:Ajouter des morceaux}** et choisis tes images, ou prends-en sur ton appareil avec **{N:Importer...}** Il faut une image par pièce : châssis, roue, tête...",
  "Glisse les pièces pour les assembler. Deux pièces qui se touchent doivent se recouvrir un peu.",
 ]),
 ('tip', "Tu n'as qu'une seule image ? **{N:Découper un personnage}** la coupe en morceaux."),
 ('h2', "2. Relier les pièces", 'liaisons'),
 ('p', "Ouvre l'onglet **{N:Physique}**. Touche une liaison en bas, puis l'endroit où deux pièces se recouvrent. Pour le ressort, la corde et la poulie, glisse le doigt d'une pièce à l'autre."),
 ('img', 'pantin/{langue}/liaisons.jpg', "L'exemple « Toutes les liaisons » : une liaison par case"),
 ('table', ["Liaison", "Ce qu'elle fait", "Pour faire"], [
  ["{N:Charnière}", "La pièce pivote autour d'un point.", "Un bras, une porte"],
  ["{N:Soudure}", "Les deux pièces restent collées. Avec **{N:Souple}**, elles balancent un peu.", "Une tête sur son cou"],
  ["{N:Ressort}", "Il s'étire, se resserre et revient.", "Un amortisseur"],
  ["{N:Corde}", "Elle retient la pièce, sans la pousser.", "Un boulet, une lanterne"],
  ["{N:Roue}", "La pièce roule, avec une suspension et un moteur.", "Une voiture"],
  ["{N:Glissière}", "La pièce coulisse le long d'un trait.", "Un ascenseur, un piston"],
  ["{N:Poulie}", "Quand une pièce monte, l'autre descend.", "Un contrepoids"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** relie tout seul les pièces qui se recouvrent. Une pièce ronde devient une roue."),
 ('h2', "3. Régler", 'regler'),
 ('p', "Touche le rond d'une liaison, ou une pièce : ses réglages s'affichent à droite."),
 ('ul', [
  "**{N:Moteur}** : la roue ou la charnière tourne toute seule. Une charnière peut aussi viser un angle, comme le bras d'une grue.",
  "**{N:Raideur}** et **{N:Amortissement (%)}** : plus c'est raide, moins ça s'écrase ; plus c'est amorti, plus vite ça arrête de rebondir.",
  "**{N:Peut casser}** : la liaison lâche si le choc est trop fort.",
  "**{N:Fixe}** : la pièce ne bouge plus, les autres bougent autour d'elle.",
  "**{N:Poids}**, **{N:Rebond (%)}** et **{N:Frottement}** se règlent pour chaque pièce. Avec plus de frottement, une roue accroche mieux la route.",
  "**{N:Se prend au doigt}** : ce réglage se voit quand rien n'est choisi. Sur **{N:Oui}**, le joueur attrape les pièces pendant le jeu, même plusieurs à la fois.",
 ]),
 ('img', 'pantin_2.jpg', "Le moteur de la roue avant : sa vitesse et sa force"),
 ('h2', "4. Essayer, puis poser", 'essayer'),
 ('ol', [
  "Touche **{N:Essayer}**. Attrape une pièce avec le doigt et tire. **{N:Ralenti}** montre bien ce qui se passe, **{N:Secouer}** vérifie que tout tient.",
  "Touche **{N:Arrêter}**, corrige si besoin, puis touche **{N:Enregistrer}**.",
  "Touche **{N:Poser dans la scène}**. Il faut aussi un sol : un objet dont le comportement est **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Pendant l'essai, le buggy roule sur un sol à bosses"),
 ('h2', "5. Le commander avec des nœuds", 'noeuds'),
 ('p', "Quatre nœuds sont faits pour lui. Tu les trouves dans la famille **{N:Physique}**, sous **{N:Pantin physique}**. Dans **{N:Pièce (vide : toutes)}**, écris le nom d'une pièce, ou laisse vide pour toutes."),
 ('img', 'pantin/{langue}/rouler.png', "Le buggy avance tant qu'on appuie sur le bouton de droite"),
 ('ul', [
  "**{N:Moteur du pantin}** : la vitesse, en tours par seconde. Un nombre négatif fait reculer, 0 coupe le moteur. Si la charnière vise un angle, écris cet angle.",
  "**{N:Casser une liaison (pantin)}** : la pièce se détache.",
  "**{N:Changer une pièce (pantin)}** : montrer, cacher, agrandir ou alourdir une pièce.",
  "**{N:Régler une liaison (pantin)}** : changer la raideur, l'amortissement ou la force du moteur.",
 ]),
 ('tip', "Dans l'outil, le moteur doit être sur **{N:Oui}**, sinon **{N:Moteur du pantin}** ne fait rien. Mets sa vitesse à 0 pour que le buggy attende le joueur."),
 ('h2', "Si ça ne marche pas", 'souci'),
 ('ul', [
  "**La liaison ne se pose pas** : touche un endroit où deux pièces se recouvrent.",
  "**Une pièce tombe toute seule** : aucune liaison ne la tient.",
  "**Tout tombe dans le vide** : le sol n'est pas **{N:Solide (ne bouge pas)}**.",
  "**La voiture n'avance pas** : monte **{N:Force du moteur}**, ou le frottement des roues.",
  "**Il manque des pièces** : un pantin physique en a 24 au plus.",
 ]),
 ('h2', "Pour aller plus loin", 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre « Toutes les liaisons » pour tout attraper au doigt, et « L'atelier du buggy » pour voir un jeu complet. Pour attacher deux objets ordinaires, il y a aussi le nœud **{N:Relier}**."),
]
