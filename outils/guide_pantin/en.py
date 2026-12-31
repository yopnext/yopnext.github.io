"""Guide « Le pantin physique » (YopNext), langue en. Mise en forme : voir outils/generer_site.py."""
TITRE = "The physics puppet"
MENU = "Physics puppet"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "Link images together in YopNext to make a buggy, a crane, a bridge or a rag doll: wheels, springs, ropes, motors, testing with your finger, and nodes."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 302."
PIED = "YopNext · Physics puppet"
BLOCS = [
 ('h2', "What it is for", 'but'),
 ('p', "A physics puppet is made of several images linked together. They fall, roll and swing for real. You can make a buggy, a crane, a bridge, a rag doll... It works in 2D scenes."),
 ('img', 'pantin_1.jpg', "The Puppet tool: parts on the left, links at the bottom, settings on the right"),
 ('tip', "For a character you animate yourself (walking, waving), choose **{N:Animé}** instead."),
 ('h2', "1. Add the parts", 'pieces'),
 ('ol', [
  "Tap **{N:Outils}**, then **{N:Pantin...}** At the top left, choose **{N:Physique}**.",
  "Tap **{N:Ajouter des morceaux}** and choose your images, or take some from your device with **{N:Importer...}** You need one image per part: chassis, wheel, head...",
  "Drag the parts to put them together. Two parts that touch must overlap a little.",
 ]),
 ('tip', "Only have one image? **{N:Découper un personnage}** cuts it into pieces."),
 ('h2', "2. Link the parts", 'liaisons'),
 ('p', "Open the **{N:Physique}** tab. Tap a link at the bottom, then the place where two parts overlap. For the spring, the rope and the pulley, drag your finger from one part to the other."),
 ('img', 'pantin/{langue}/liaisons.jpg', "The “All the links” example: one link per box"),
 ('table', ["Link", "What it does", "Good for"], [
  ["{N:Charnière}", "The part pivots around a point.", "An arm, a door"],
  ["{N:Soudure}", "The two parts stay stuck together. With **{N:Souple}**, they sway a little.", "A head on its neck"],
  ["{N:Ressort}", "It stretches, squeezes and comes back.", "A shock absorber"],
  ["{N:Corde}", "It holds the part back, without pushing it.", "A wrecking ball, a lantern"],
  ["{N:Roue}", "The part rolls, with a suspension and a motor.", "A car"],
  ["{N:Glissière}", "The part slides along a line.", "A lift, a piston"],
  ["{N:Poulie}", "When one part goes up, the other goes down.", "A counterweight"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** links the overlapping parts for you. A round part becomes a wheel."),
 ('h2', "3. Adjust", 'regler'),
 ('p', "Tap the circle of a link, or a part: its settings appear on the right."),
 ('ul', [
  "**{N:Moteur}**: the wheel or hinge turns by itself. A hinge can also aim at an angle, like the arm of a crane.",
  "**{N:Raideur}** and **{N:Amortissement (%)}**: the stiffer it is, the less it squashes; the more damping, the sooner it stops bouncing.",
  "**{N:Peut casser}**: the link gives way if the shock is too strong.",
  "**{N:Fixe}**: the part no longer moves, the others move around it.",
  "**{N:Poids}**, **{N:Rebond (%)}** and **{N:Frottement}** are set for each part. With more friction, a wheel grips the road better.",
  "**{N:Se prend au doigt}**: this setting shows when nothing is selected. On **{N:Oui}**, the player can grab the parts during the game, even several at once.",
 ]),
 ('img', 'pantin_2.jpg', "The front wheel motor: its speed and its power"),
 ('h2', "4. Try it, then place it", 'essayer'),
 ('ol', [
  "Tap **{N:Essayer}**. Grab a part with your finger and pull. **{N:Ralenti}** shows clearly what happens, **{N:Secouer}** checks that everything holds.",
  "Tap **{N:Arrêter}**, fix things if needed, then tap **{N:Enregistrer}**.",
  "Tap **{N:Poser dans la scène}**. You also need a ground: an object whose behavior is **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "During the test, the buggy drives over a bumpy ground"),
 ('h2', "5. Control it with nodes", 'noeuds'),
 ('p', "Four nodes are made for it. You will find them in the **{N:Physique}** family, under **{N:Pantin physique}**. In **{N:Pièce (vide : toutes)}**, type the name of a part, or leave it empty for all of them."),
 ('img', 'pantin/{langue}/rouler.png', "The buggy moves forward as long as the right button is held"),
 ('ul', [
  "**{N:Moteur du pantin}**: the speed, in turns per second. A negative number goes backwards, 0 switches the motor off. If the hinge aims at an angle, type that angle.",
  "**{N:Casser une liaison (pantin)}**: the part comes off.",
  "**{N:Changer une pièce (pantin)}**: show, hide, enlarge a part or make it heavier.",
  "**{N:Régler une liaison (pantin)}**: change the stiffness, the damping or the motor power.",
 ]),
 ('tip', "In the tool, the motor must be on **{N:Oui}**, otherwise **{N:Moteur du pantin}** does nothing. Set its speed to 0 so the buggy waits for the player."),
 ('h2', "If it doesn't work", 'souci'),
 ('ul', [
  "**The link won't stay**: tap a place where two parts overlap.",
  "**A part falls by itself**: no link is holding it.",
  "**Everything falls into the void**: the ground is not **{N:Solide (ne bouge pas)}**.",
  "**The car doesn't move**: raise **{N:Force du moteur}**, or the friction of the wheels.",
  "**Some parts are missing**: a physics puppet has 24 at most.",
 ]),
 ('h2', "Going further", 'plus'),
 ('p', "In **{N:Exemples}**, open “All the links” to grab everything with your finger, and “The buggy workshop” to see a complete game. To attach two ordinary objects, there is also the **{N:Relier}** node."),
]
