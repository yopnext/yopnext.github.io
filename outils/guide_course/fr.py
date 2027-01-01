TITRE = 'Faire une course 3D avec des adversaires dans YopNext'
MENU = 'Faire une course (3D)'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = "Un circuit, des adversaires qui conduisent tout seuls, la place, les tours et l'arrivée : une course 3D complète dans YopNext, avec quelques nœuds."
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 318. Les captures sont en français.'
PIED = 'YopNext · Faire une course (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Il te faut un véhicule à conduire : [une voiture](guide:voiture) ou [une moto volante](guide:vaisseau). Cette aide ajoute la course autour.'),
 ('img', 'course_1.jpg', 'La place, le tour, la mini-carte et le compteur de « Motos du désert »'),

 ('h2', '1. Le circuit', 'circuit'),
 ('ol', [
  'Pose de petits objets, par exemple des **{N:Plaque}**, au milieu de la piste : un tous les 15 mètres environ, et un de plus dans les virages.',
  'Donne-leur à tous le même tag, par exemple `piste`.',
  'Décoche **{N:Visible}** : le joueur ne les verra pas, mais le circuit marche quand même.',
 ]),
 ('att', "Pose-les **dans l'ordre de la course** : c'est l'ordre de la liste **{N:Objets de la scène}** qui compte. Le premier est la ligne de départ, et il en faut au moins 3."),

 ('h2', '2. Les adversaires', 'adversaires'),
 ('p', 'Ajoute une voiture ou une moto de plus, puis ces deux nœuds :'),
 ('img', 'course/{langue}/rivale.png', 'La rivale fait le tour du circuit, encore et encore'),
 ('ul', [
  'Elle **conduit vraiment** : elle freine avant les virages, suit les bosses et revient sur la piste si elle est bloquée.',
  '**{N:Vitesse}** est en mètres par seconde : 22 = environ 80 km/h. Trop forte pour le joueur ? Baisse ce nombre.',
  'Plusieurs adversaires : un nœud **{N:Suivre le parcours}** pour chacun, avec une vitesse un peu différente.',
 ]),

 ('h2', '3. La place et le tour', 'place'),
 ('p', 'Le nœud vert **{N:Course (3D)}** sait tout de la course. Ici, la variable `place` suit la place du joueur. Montre-la avec un texte : `{place}`.'),
 ('img', 'course/{langue}/place.png', 'La place du joueur, 5 fois par seconde'),
 ('ul', [
  '**{N:Sa place}** : 1 = il est premier.',
  '**{N:Son tour}** : le tour en cours, 1 au départ.',
  '**{N:Ses tours finis}** : 0 au départ.',
  '**{N:Combien de concurrents}** : le joueur est compté.',
  "**{N:Distance à la piste (m)}** : pour savoir s'il est sorti.",
 ]),
 ('tip', 'Couper à travers ne sert à rien : il faut passer par toutes les étapes. Dans ta scène HUD, ajoute aussi la **{N:Mini-carte}** et le **{N:Compteur de vitesse}**.'),

 ('h2', "4. L'arrivée", 'arrivee'),
 ('p', "L'événement **{N:Quand un tour est fini}** part à chaque passage sur la ligne. Au bout de 3 tours, la course est finie :"),
 ('img', 'course/{langue}/arrivee.png', "Au bout de 3 tours : un message, et la moto s'arrête"),
 ('p', "Pour savoir s'il a gagné, regarde **{N:Sa place}** à ce moment-là."),

 ('h2', '5. Le joueur sort de la piste', 'piste'),
 ('p', "Chaque seconde, on regarde s'il est loin. À plus de 20 mètres, on le repose sur le circuit :"),
 ('img', 'course/{langue}/piste.png', 'Perdu dans le désert ? Retour sur la piste'),

 ('h2', 'Si ça ne marche pas', 'souci'),
 ('ul', [
  '**La place reste à 0** : il faut au moins un adversaire avec **{N:Suivre le parcours}**, réglé sur **{N:Course (en boucle)}** ou **{N:Course avec dépassements (en boucle)}**.',
  "**Les adversaires vont n'importe où** : les étapes ne sont pas dans l'ordre. Regarde la liste **{N:Objets de la scène}**.",
  '**Un adversaire coupe un virage** : ajoute une étape au milieu du virage.',
 ]),

 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre « Motos du désert » : 3 tours contre 3 rivales, un compte à rebours, des turbos et ses propres boutons. Tout est fait avec des nœuds. Lis aussi [Caméra d'une scène 3D](guide:camera-3d) et [Moteur, poussière et traces](guide:objet#moteur)."),
]
