"""Guide « Parcours » (YopNext), langue de. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Den Weg der Gegner zeichnen'
MENU = 'Einen Weg erstellen'
SOUS_TITRE = 'Anleitung · mit Bildern'
DESCRIPTION = 'Zeichne in YopNext mit dem Finger den Weg, dem Gegner, ein Auto oder eine Wache folgen: Kurven, Kreuzungen, Pausen. Der Knoten „Strecke folgen“ erledigt den Rest.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Für YopNext, ab Version 309.'
PIED = 'YopNext · Einen Weg erstellen'
BLOCS = [
 ('h2', 'Wozu das gut ist', 'but'),
 ('p', 'Monster, die auf deine Burg zulaufen, eine Wache auf ihrer Runde, ein Zug auf Schienen: Du zeichnest einen **Weg** mit dem Finger in die Szene, und deine Objekte folgen ihm von allein. Im Spiel ist er unsichtbar.'),
 ('h2', '1. Den Weg zeichnen', 'dessiner'),
 ('ol', ['Tippe in einer 2D-Szene auf **{N:+ Ajouter...}**, dann auf **{N:Créer un parcours}**.', 'Ein Weg mit 3 Punkten ist schon da. Tippe in die Szene: Er geht bis zu deinem Finger weiter.', 'Ziehe einen Punkt, um ihn zu verschieben, oder ein kleines **+**, um dazwischen einen hinzuzufügen.']),
 ('img', 'parcours_1.jpg', 'Der Weg kommt mit 3 Punkten: grün der Start, rot das Ziel'),
 ('h2', '2. Eine Kreuzung machen', 'carrefour'),
 ('ol', ['Tippe auf einen Punkt des Wegs: Daneben erscheint ein **blauer Pfeil**.', 'Ziehe diesen Pfeil ins Leere: Er macht einen zweiten Ausgang. Ziehe ihn zu einem anderen Punkt: Er verbindet sich damit.', 'Der Punkt wird zur Raute, und das Fenster fragt, wie der Ausgang gewählt wird.']),
 ('ul', ['**{N:Au hasard}**: Stelle die Chance jedes Ausgangs mit − und + ein.', '**{N:Chacun son tour}**: Der Erste nimmt Ausgang 1, der Nächste Ausgang 2, und so weiter.', '**{N:Selon une variable}**: Die Variable ist 1, also Ausgang 1; sie ist 2, also Ausgang 2. Praktisch für eine Weiche.']),
 ('img', 'parcours_2.jpg', 'Eine Kreuzung mit zwei Ausgängen: Die Raute ist der gewählte Punkt'),
 ('h2', '3. Den Weg einstellen', 'regler'),
 ('ul', ['**{N:Attendre ici}**: Das Objekt bleibt an diesem Punkt einige Sekunden stehen.', '**{N:Départ ici}**: Der Weg beginnt an diesem Punkt.', '**{N:Enlever le point}**: Seine Nachbarn verbinden sich.', '**{N:Virages arrondis}**: Es biegt sanft ab statt auf einen Schlag.', '**{N:Voir passer}**: Kleine Kreise laufen den Weg ab, ohne das Spiel zu starten.', '**{N:Fini}** legt den Weg ab. Zurück zu ihm: antippen, dann **{N:Modifier le parcours...}** im Fenster **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}** mit runden Kurven'),
 ('h2', '4. Ihm folgen lassen', 'suivre'),
 ('ol', ['Füge bei den Knoten **{N:Suivre le parcours}** nach dem Ereignis deiner Wahl hinzu.', 'Wähle das Objekt, dann den Weg: Der erste der Szene ist schon gewählt.', 'Starte das Spiel: Das Objekt stellt sich an den Start und läuft los.']),
 ('ul', ['Am Ende: **{N:Une fois}** es bleibt stehen, **{N:En boucle}** es fängt neu an, **{N:Aller-retour}** es geht zurück.', 'Zu mehreren: **{N:En file}**, **{N:Chacun sa voie}** nebeneinander, oder **{N:Ils se dépassent}**, wenn einer schneller ist.', 'Sein Bild: **{N:Image retournée}**, wenn es nach links geht, oder **{N:Image qui tourne}** für ein Auto von oben.']),
 ('img', 'parcours_4.jpg', 'Der Knoten: das Objekt, der Weg, was am Ende passiert, die Geschwindigkeit'),
 ('h2', '5. Wenn es ankommt', 'arrivee'),
 ('p', 'Der Knoten **{N:Quand arrive au bout du chemin}** startet bei jeder Ankunft: zum Beispiel ein Leben abziehen, dann den Gegner zerstören. Für eine Welle von Monstern mach Kopien mit **{N:Faire apparaître}** und lass jede Kopie dem Weg folgen.'),
 ('h2', '6. In einer anderen Szene benutzen', 'autre-scene'),
 ('p', '**{N:Fini}** legt den Weg auch bei den Dateien des Projekts ab: **{N:Assets...}**, Ordner **{N:Parcours}**. Dort kannst du ihn umbenennen, duplizieren oder löschen.'),
 ('ul', ['Öffne die andere Szene, dann **{N:Assets...}**, Ordner **{N:Parcours}**: Wähle ihn und tippe auf **{N:Placer}**.', 'Es ist eine **Kopie**: Änderungen daran ändern den Weg der ersten Szene nicht.', '**{N:Modifier}** öffnet die Zeichnung wieder, wenn dieser Weg in der offenen Szene ist.']),
 ('img', 'parcours_5.jpg', 'Der Ordner der Wege, mit einer kleinen Zeichnung von jedem'),
 ('h2', 'Gut zu wissen', 'savoir'),
 ('ul', ['Ein Weg, der zu seinem Start zurückkehrt, geht endlos im Kreis: Er hat kein Ziel.', '**{N:Course (en boucle)}** funktioniert auf einem Rundweg ohne Kreuzung.', 'Der Weg ist ein Objekt der Liste: Du kannst ihn verschieben, vergrößern oder duplizieren.', 'Nur in 2D-Szenen. In 3D nimm **{N:Étapes par tag}**: Objekte mit demselben Tag dienen als Etappen.']),
 ('h2', 'Mehr dazu', 'plus'),
 ('p', 'Um deine Figuren aufzuhalten: [die Zone mit mehreren Punkten](guide:zone-points). Andere Bewegungsarten: [das Verhalten](guide:comportement).'),
]
