TITRE = 'Make a hover bike you can drive in YopNext'
MENU = 'Make a hover bike (3D)'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'A hover bike or a 3D hovercraft that floats above the ground, follows the slopes and leans in the turns in YopNext: controls, settings, boost and nodes.'
DEPUIS = 'ℹ️ For YopNext, from version 318. The screenshots are in French.'
PIED = 'YopNext · Make a hover bike (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'The ready-made bike', 'prete'),
 ('ol', [
  'In a 3D scene, tap **{N:+ Ajouter...}**, then **{N:Moto volante}**.',
  'Tap **{N:▶  Jouer}**. It hovers **without a single node**, and the camera follows it.',
 ]),
 ('img', 'vaisseau_1.jpg', 'The game “Desert Bikes”, which you can open in {N:Exemples}'),

 ('h2', 'Driving', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: it moves forward. **{N:Freiner}**: it slows down, but never reverses.',
  '**{N:Reculer}**: a separate button, to get unstuck.',
  '**<** and **>**: it turns and leans. If your finger slips off the button, it keeps turning until you lift it.',
  'On PC: the arrow keys.',
 ]),
 ('p', 'It follows the slopes by itself and never flips over. A cliff that is too steep stops it.'),

 ('h2', 'The settings', 'reglages'),
 ('p', 'Choose the bike. In **{N:Réglages}**, section **{N:Comportement}**, tap **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'The {N:Vaisseau} way of moving and its settings'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: the distance between the ground and the bike.',
  '**{N:Penche (°)}**: how far it leans in the turns. 0 = it stays flat.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** and **{N:Freins}**: the bigger the number, the faster it goes, starts or stops.',
  '**{N:Adhérence (%)}**: the smaller the number, the more it slides sideways in the turns.',
 ]),
 ('tip', 'The **{N:Commandes}** are the same as for the car: buttons, joystick, or tilting the device. Read [Make a car](guide:voiture#reglages).'),

 ('h2', 'With your own 3D model', 'modele'),
 ('p', 'Import your model and place it in the scene. In **{N:Réglages}**, section **{N:Comportement}**, choose **{N:Vaisseau}**. It works for a bike, a spaceship, a flying carpet...'),

 ('h2', 'The boost', 'turbo'),
 ('p', 'Place an object on the track, an arrow for example, and give it the tag `turbo`. Then add these two nodes:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'The bike touches an arrow: 45 km/h more for 1.3 seconds'),
 ('p', 'The **{N:Turbo (véhicule 3D)}** node also works with a car. Braking cuts the effect.'),

 ('h2', 'Controlling the bike with nodes', 'commander'),
 ('p', 'The **{N:Commander le véhicule (3D)}** node drives instead of the player. Example: the bike waits 3 seconds before it starts.'),
 ('img', 'vaisseau/{langue}/depart.png', 'A standing start, like in a real race'),
 ('ul', [
  "**{N:L'arrêter}**: it brakes and no longer responds. **{N:Laisser conduire}**: the player takes over again.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: for a movie scene or a driver of your own.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: the steering only.',
  '**{N:Remettre sur la piste}**: it is put back in the middle of the circuit, stopped, facing the right way.',
 ]),
 ('att', 'An order lasts until **{N:Laisser conduire}**. If the player can no longer drive, this is the node that is missing.'),
 ('p', 'Your character can also get on and off the bike (version 319): read [Get in and out of a vehicle](guide:monter).'),

 ('h2', 'If it does not work', 'souci'),
 ('ul', [
  '**{N:Vaisseau} is not in the list**: it only exists in a 3D scene.',
  '**It goes backwards when I accelerate**: the front of your model is on the wrong side. Turn it around in a 3D program, or use another one.',
  '**It goes through a wall**: set the wall to **{N:Solide (ne bouge pas)}**.',
  '**The boost does nothing**: the tag of the object and the tag in the node must be written the same way.',
 ]),

 ('h2', 'Going further', 'plus'),
 ('p', 'Add opponents: [Make a race](guide:course). Draw your own buttons and stick them to the edges of the screen: [Buttons and interface](guide:interface#hud). Draw the desert: [3D terrain](guide:terrain).'),
]
