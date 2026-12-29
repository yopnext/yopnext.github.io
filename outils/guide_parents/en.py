"""Guide « Parents, enfants et groupes » (YopNext), langue en. Mise en forme : voir outils/generer_site.py."""
TITRE = "Parents, children and groups"
MENU = "Parents and groups"
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = "In YopNext, an object can have a parent: the sword follows the hero, the health bar follows the enemy. Groups tidy the object list and can be hidden or locked in one tap."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 294."
PIED = "YopNext · Parents and groups"
BLOCS = [

 ('h2', "What it is for", 'but'),
 ('p', "A **child** follows its **parent**: when the parent moves, turns, grows or flips, the child does the same. It is perfect for a sword in a hero's hand, a hat, a health bar above an enemy or the flames of a spaceship."),
 ('p', "A **group** does not move anything: it tidies the object list, like a folder."),

 ('h2', "1. Give an object a parent", 'parent'),
 ('p', "There are two ways, pick the one you like."),
 ('ul', [
  "**With the menu**: tap the object, open **{N:Réglages}**, then the **{N:Place}** part. At the very bottom, the **{N:Parent}** menu shows the objects of the scene: tap the one that must be the parent.",
  "**By dragging**: in **{N:Objets de la scène}**, keep your finger on a line for a moment, then drag it onto the object that must be its parent. A small label tells you what is going to happen.",
 ]),
 ('img', 'parents_1.jpg', "\"Sol 2\" is dragged onto \"Plateforme\": the label says so. On the right, the {N:Parent} menu"),
 ('tip', "A mistake? Tap **↶**: everything comes back as before."),

 ('h2', "2. Read the object list", 'liste'),
 ('ul', [
  "A child is written under its parent, shifted to the right, with a small corner **└**.",
  "The arrow **▼** in front of a parent folds its children away, to save room. Tap it again to see them.",
  "A child can have children of its own.",
 ]),

 ('h2', "3. Remove a parent", 'enlever'),
 ('p', "In the **{N:Parent}** menu, choose **{N:(aucun)}**. Or drag the child's line onto an empty spot of the list: the label says **{N:libre}**."),
 ('img', 'parents_2.jpg', "The {N:Parent} menu opened: {N:(aucun)} removes the parent"),

 ('h2', "4. What the child follows", 'suit'),
 ('ul', [
  "**Position**: it moves with its parent.",
  "**Rotation**: it turns around its parent.",
  "**Size**: it grows and shrinks with it.",
  "**Mirror** (in 2D): when the hero turns round to go left, his sword goes to the other side.",
 ]),
 ('p', "This works in the editor and during the game. The child stays free: your nodes can still move it, it is simply carried along by its parent as well."),
 ('tip', "**{N:Dupliquer}** on a parent also copies its children. If you delete a parent, its children are not deleted: they move up one level."),

 ('h2', "5. Tidy up with groups", 'groupes'),
 ('ul', [
  "Tap an object, then **{N:Nouveau groupe}**: it goes into a new group.",
  "To add another object, drag its line onto the group title, or choose the group in the **{N:Groupe}** menu of **{N:Réglages}**.",
  "Tap the group title to change its name, or **{N:Défaire}** to remove it (the objects stay).",
  "The eye and the padlock of the title hide or lock all the objects of the group at once.",
  "The arrow **▼** folds the group.",
 ]),

 ('h2', "Good to know", 'savoir'),
 ('ul', [
  "An object cannot be the parent of its own parent: YopNext does not offer it.",
  "A child has no **{N:Groupe}** menu: it is stored with its parent.",
  "The followed mirror works in 2D, with an image or a series of images.",
  "If the child also moves with physics (it falls, it rolls), it is pulled by both: prefer **{N:Décor (traversable)}** for a child.",
 ]),

 ('h2', "Going further", 'plus'),
 ('p', "All the settings of the window are in [The settings of an object](guide:objet). For an object made of several pieces that you reuse, see [Create a prefab](guide:prefab)."),
]
