TITRE = 'Get in and out of a vehicle in YopNext'
MENU = 'Get in and out of a vehicle (3D)'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'Your character walks, gets into a car or onto a hover bike, drives, then gets out again in YopNext: the box to tick, the visible driver, the buttons and the nodes.'
DEPUIS = 'ℹ️ For YopNext, from version 319. The screenshots are in French.'
PIED = 'YopNext · Get in and out of a vehicle (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Without any node', 'simple'),
 ('ol', [
  'In a 3D scene, tap **{N:+ Ajouter...}** and add **{N:Chevalier animé}**, then **{N:Voiture}** or **{N:Moto volante}**.',
  'Select the vehicle. In **{N:Réglages}**, section **{N:Comportement}**, tap **{N:Réglages...}**.',
  'Tick **{N:On peut monter dedans}**.',
  'Tap **{N:▶  Jouer}**. Walk your character up to the vehicle: the **{N:Monter (véhicule)|Monter}** button appears. At the wheel, it becomes **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Next to the truck: the {N:Monter (véhicule)|Monter} button appears'),
 ('p', 'The buttons and the camera switch from the character to the vehicle by themselves. While nobody is inside, it waits, parked, engine off. On PC: the E key.'),

 ('h2', 'Seeing the driver', 'conducteur'),
 ('p', 'The **{N:Conducteur}** setting offers **{N:Caché}** (the character disappears into the vehicle) or **{N:Visible}** (you see them sitting on it, for a bike or a kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. The knight sits on the bike'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: moves the character up or down on the seat.',
  '**{N:Siège avant (m)}**: moves them forward, or backward with a negative number.',
 ]),
 ('tip', 'Your character sits down if its 3D model has an animation whose name starts with `Sit`. The knight provided has one. Otherwise it stays standing.'),

 ('h2', 'Your own button', 'bouton'),
 ('p', "In your HUD scene, add a **{N:Bouton d'action}** and choose **{N:Monter / descendre (véhicule)|Monter / descendre}** in **{N:Ce bouton fait}**. It replaces the button provided."),
 ('p', 'Your other buttons only show when they are useful: the pedals at the wheel, the jump on foot.'),

 ('h2', 'With nodes', 'noeuds'),
 ('p', 'The **{N:Quand on monte / descend (3D)}** node starts whatever you want at that moment: a message, a sound, some music.'),
 ('img', 'monter/{langue}/monte.png', 'A message when the character gets into the car'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: choose the vehicle, then **{N:On monte}** or **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: makes a character get in or out. **{N:L'un ou l'autre}**: they get out if they are inside, otherwise they get in.",
  '**{N:Si est dans un véhicule (3D)}**: two outputs, yes and no. Example: the guard does not attack a player in a car.',
 ]),
 ('p', 'With **{N:Monter (de loin)}**, the character gets in even from the other end of the scene. Example: tap the car to get in.'),
 ('img', 'monter/{langue}/toucher.png', 'Tapping the car is enough to get in'),

 ('h2', 'If it does not work', 'souci'),
 ('ul', [
  '**No button**: move closer, and check that the box is ticked.',
  '**Still no button**: your character must be set to **{N:Personnage (joystick, saut)}**, and its **{N:Commandes}** must not be **{N:Aucune}**.',
  '**The car leaves without me**: the **{N:On peut monter dedans}** box is not ticked.',
  '**The bike keeps its rider when parked**: it comes from an older version. Delete its file in **{N:Assets}**, then add it again.',
  '**None of this in 2D**: vehicles only exist in a 3D scene.',
 ]),

 ('h2', 'Going further', 'plus'),
 ('p', 'In **{N:Exemples}**, open “Getting into a vehicle”: a knight, a truck and a hover bike. Also read [Make a car](guide:voiture) and [Make a hover bike](guide:vaisseau).'),
]
