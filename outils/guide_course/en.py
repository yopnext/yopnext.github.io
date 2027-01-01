TITRE = 'Make a 3D race with opponents in YopNext'
MENU = 'Make a race (3D)'
SOUS_TITRE = 'Guide · with screenshots'
DESCRIPTION = 'A circuit, opponents that drive by themselves, the position, the laps and the finish: a complete 3D race in YopNext, with just a few nodes.'
DEPUIS = 'ℹ️ For YopNext, from version 318. The screenshots are in French.'
PIED = 'YopNext · Make a race (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'You need a vehicle to drive: [a car](guide:voiture) or [a hover bike](guide:vaisseau). This guide adds the race around it.'),
 ('img', 'course_1.jpg', 'The position, the lap, the mini-map and the speedometer of “Desert Bikes”'),

 ('h2', '1. The circuit', 'circuit'),
 ('ol', [
  'Place small objects, **{N:Plaque}** shapes for example, in the middle of the track: one about every 15 metres, and an extra one in the bends.',
  'Give them all the same tag, for example `track`.',
  'Untick **{N:Visible}**: the player will not see them, but the circuit still works.',
 ]),
 ('att', 'Place them **in the order of the race**: what counts is the order of the **{N:Objets de la scène}** list. The first one is the starting line, and you need at least 3.'),

 ('h2', '2. The opponents', 'adversaires'),
 ('p', 'Add one more car or bike, then these two nodes:'),
 ('img', 'course/{langue}/rivale.png', 'The rival goes round the circuit, again and again'),
 ('ul', [
  'It **really drives**: it brakes before the bends, follows the bumps and returns to the track if it gets stuck.',
  '**{N:Vitesse}** is in metres per second: 22 = about 80 km/h. Too strong for the player? Lower this number.',
  'Several opponents: one **{N:Suivre le parcours}** node for each, with a slightly different speed.',
 ]),

 ('h2', '3. The position and the lap', 'place'),
 ('p', "The green node **{N:Course (3D)}** knows everything about the race. Here, the variable `position` follows the player's position. Show it with a text: `{position}`."),
 ('img', 'course/{langue}/place.png', "The player's position, 5 times per second"),
 ('ul', [
  '**{N:Sa place}**: 1 = the player is first.',
  '**{N:Son tour}**: the current lap, 1 at the start.',
  '**{N:Ses tours finis}**: 0 at the start.',
  '**{N:Combien de concurrents}**: the player is counted.',
  '**{N:Distance à la piste (m)}**: to know if the player has left the track.',
 ]),
 ('tip', 'Cutting across is useless: you have to go through all the steps. In your HUD scene, also add the **{N:Mini-carte}** and the **{N:Compteur de vitesse}**.'),

 ('h2', '4. The finish', 'arrivee'),
 ('p', 'The **{N:Quand un tour est fini}** event fires each time the line is crossed. After 3 laps, the race is over:'),
 ('img', 'course/{langue}/arrivee.png', 'After 3 laps: a message, and the bike stops'),
 ('p', 'To know if the player has won, look at **{N:Sa place}** at that moment.'),

 ('h2', '5. The player leaves the track', 'piste'),
 ('p', 'Every second, we check how far away the player is. Beyond 20 metres, we put the bike back on the circuit:'),
 ('img', 'course/{langue}/piste.png', 'Lost in the desert? Back on the track'),

 ('h2', 'If it does not work', 'souci'),
 ('ul', [
  '**The position stays at 0**: you need at least one opponent with **{N:Suivre le parcours}**, set to **{N:Course (en boucle)}** or **{N:Course avec dépassements (en boucle)}**.',
  '**The opponents go all over the place**: the steps are not in the right order. Check the **{N:Objets de la scène}** list.',
  '**An opponent cuts a bend**: add a step in the middle of the bend.',
 ]),

 ('h2', 'Going further', 'plus'),
 ('p', 'In **{N:Exemples}**, open “Desert Bikes”: 3 laps against 3 rivals, a countdown, boosts and its own buttons. Everything is made with nodes. Also read [Camera of a 3D scene](guide:camera-3d) and [Engine, dust and tyre marks](guide:objet#moteur).'),
]
