"""Guide « Zone à plusieurs points » (YopNext), langue en. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Draw a multi-point zone'
MENU = 'Multi-point zone'
SOUS_TITRE = "Guide · with screenshots"
DESCRIPTION = 'In YopNext, draw an invisible wall, the edge of a lake or the border of your level with your finger: no entry, no exit, or simple detection. And one button shows everything that blocks in the scene.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ For YopNext, from version 307."
PIED = 'YopNext · Multi-point zone'
BLOCS = [
 ('h2', 'What it is for', 'but'),
 ('p', 'An invisible wall, the edge of a lake, a cliff, the border of your whole level: the **multi-point zone** is drawn with your finger, right in the scene, in any shape you like. It is invisible during the game.'),
 ('h2', '1. Draw the zone', 'dessiner'),
 ('ol', ['In a 2D scene, tap **{N:+ Ajouter...}**, then **{N:Zone à plusieurs points}**.', 'A rectangle with 4 points appears in the middle of the screen: drag its points to give it your shape.', 'Prefer to start from scratch? Tap **{N:Tout effacer}**, then the scene: each tap places a point, and tapping the first point closes the outline.']),
 ('img', 'zone_points_0.jpg', 'The zone arrives as a rectangle: just move its points'),
 ('tip', 'With two fingers you move the view without placing a point.'),
 ('h2', '2. Choose what it does', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (red): nobody can get inside. For a wall, a rock, a lake.", '**{N:Interdit de sortir}** (blue): what is inside cannot get out. For the border of a level or an arena.', '**{N:Ne bloque pas}** (green): you walk through it, but it knows when it is touched.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: the shadow is on the side you cannot go to'),
 ('h2', '3. Change the shape', 'changer'),
 ('ul', ['Drag a point to move it.', 'Drag a small **+** to add a point there.', 'Tap a point (it turns white), then **{N:Enlever le point}**.', 'A mistake? Use the **↶** and **↷** arrows at the top of the screen.', '**{N:Fini}** puts the zone away. To come back: tap it, then **{N:Modifier les points...}** in the **{N:Réglages}** window.']),
 ('img', 'zone_points_2.jpg', 'The small + signs add a point; the white point is the one just touched'),
 ('att', 'If the outline crosses itself, YopNext warns you in orange: while it does, the zone blocks nothing.'),
 ('h2', '4. React when it is touched', 'noeuds'),
 ('p', 'The **{N:Quand se touchent}** node works with all three kinds: choose your hero and the zone. With **{N:Interdit de sortir}**, it fires when the hero reaches the edge.'),
 ('h2', '5. See what blocks', 'voir'),
 ('p', 'Your hero stops for no reason? In the top bar, tap the button with the small brick wall: everything that stops the characters is outlined in red, even what is invisible or transparent. Tap it again to turn it off.'),
 ('img', 'zone_points_4.jpg', 'In red: everything solid in the scene'),
 ('h2', 'Good to know', 'savoir'),
 ('ul', ['The zone is an object in the list: you can move it, resize it, rotate it, duplicate it.', 'To select it with your finger, tap its drawing: the inside, or the edge for **{N:Interdit de sortir}**.', 'Only in 2D scenes.']),
 ('h2', 'Going further', 'plus'),
 ('p', 'For the shape of a single image, set its [contact area](guide:zone) instead. Ways of moving: [the behaviour](guide:comportement).'),
]
