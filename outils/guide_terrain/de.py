"""Guide « terrain » (YopNext), langue : de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Eine 3D-Landschaft in YopNext erschaffen"
MENU = "3D-Gelände"
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = "Berge, Flüsse, Wälder: eine 3D-Landschaft in YopNext mit dem Finger formen, bemalen und bepflanzen und dann im Spiel darauf laufen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 304. Die Screenshots sind auf Französisch."
PIED = "YopNext · 3D-Gelände"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Mit diesem Werkzeug machst du den Boden deines 3D-Spiels mit dem Finger: Berge, Täler, Wege, Wälder, Seen. Du kannst auch mit einer fertigen Landschaft beginnen und sie ändern."),
 ('h2', "Deine erste Landschaft in 1 Minute", 'ouvrir'),
 ('ol', [
  "Öffne eine 3D-Szene, dann **{N:Outils}** → **{N:Terrain 3D...}**.",
  "Wähle im Reiter **{N:Relief}** eine Vorlage in der Liste unter **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** oder **{N:Falaises}**.",
  "Tippe auf **{N:Créer}**. Die Landschaft erscheint, schon in Farbe.",
 ]),
 ('img', 'terrain_1.jpg', "Der Reiter {N:Relief} mit der Vorlage {N:Montagnes}"),
 ('tip', "Ein Finger malt, zwei Finger bewegen die Ansicht. Mit **{N:Vue}** drehst du die Ansicht mit nur einem Finger, **{N:Dessus}** zeigt alles von oben. **↶** macht den letzten Strich rückgängig."),
 ('h2', "Den Boden formen", 'relief'),
 ('p', "Wähle ein Werkzeug und ziehe den Finger über den Boden. Je länger du bleibst, desto stärker wirkt es:"),
 ('ul', [
  "**{N:Monter}** und **{N:Creuser}**: ein Hügel, ein Loch. Die sechs gelben Kreise ändern die Form des Pinsels.",
  "**{N:Aplatir}**: eine ebene Stelle für ein Haus oder eine Straße.",
  "**{N:Lisser}**: macht zu steile Hänge sanfter.",
  "**{N:Bosses}**: ein unebener, natürlicherer Boden.",
  "**{N:Paliers}**: große Stufen.",
  "**{N:Taille}** und **{N:Force}**: die Breite des Pinsels und seine Kraft.",
 ]),
 ('p', "**{N:Plat}** macht alles wieder eben, **{N:Tout lisser}** glättet die ganze Landschaft. **{N:Image → relief}** macht das Relief aus einem grauen Bild deines Projekts: Schwarz = unten, Weiß = oben."),
 ('tip', "Objekte auf dem Boden gehen mit ihm hoch und runter."),
 ('h2', "Den Boden bemalen", 'peinture'),
 ('img', 'terrain_2.jpg', "Der Reiter {N:Peinture}: ein mit dem Finger gemalter Erdweg"),
 ('p', "Du hast vier Schichten. Tippe auf eine Schicht, wähle darunter ihr Bild (Gras, Erde, Fels, Sand, Schnee...) und male."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext malt von allein nach Höhe und Hang. Sobald du von Hand malst, wird das Häkchen entfernt.",
  "**{N:Remplir}**: legt die gewählte Schicht überall hin.",
  "**Deine eigenen Bilder**: Importiere sie als PNG in die Assets, Ordner **{N:Images}**. Sie kommen nach denen von YopNext, mit dem Pfeil ▶.",
 ]),
 ('h2', "Bäume und Felsen pflanzen", 'plantes'),
 ('img', 'terrain_3.jpg', "Der Reiter {N:Plantes}: Tannen, Bäume und Felsen gemischt"),
 ('ol', [
  "Tippe an, was du pflanzen willst. Du kannst mehrere wählen, YopNext mischt sie.",
  "Tippe auf **{N:Planter}** und ziehe den Finger über den Boden. **{N:Densité}** setzt sie dichter oder weiter, **{N:Grandeur}** ändert ihre Größe.",
  "Zum Entfernen tippe auf **{N:Arracher}** und fahre noch einmal darüber.",
 ]),
 ('tip', "Deine importierten 3D-Modelle sind auch da. Höchstens 2 000 Pflanzen sind möglich. Sie sind Dekoration: Der Spieler läuft hindurch, und ein Knoten kann sie nicht auswählen. Für einen Baum, der blockiert, setze ein richtiges Objekt."),
 ('h2', "Wasser hinzufügen", 'eau'),
 ('img', 'terrain_4.jpg', "Der Reiter {N:Eau}: eine Insel, eine Lagune"),
 ('p', "Setze das Häkchen bei **{N:Eau}**: Es füllt alles, was tiefer als seine Höhe liegt. Für einen See grabe ein Loch, für einen Fluss eine lange Rinne."),
 ('ul', [
  "**{N:Hauteur}**: hebt oder senkt den Wasserspiegel.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: fertige Farben. **{N:Autre...}**: jede Farbe, die du willst.",
  "**{N:Opacité}** und **{N:Vagues}**: den Grund sehen oder nicht, und die Bewegung des Wassers.",
 ]),
 ('h2', "Im Spiel", 'jeu'),
 ('img', 'terrain_6.jpg', "Die Landschaft im Spiel"),
 ('p', "Schließe das Werkzeug mit dem Kreuz und tippe auf **{N:▶  Jouer}**: Das Gelände ist schon fest, du musst nichts einstellen."),
 ('ul', [
  "Eine **{N:Personnage (joystick, saut)}** läuft über die Hänge, ein Objekt mit **{N:Tombe (gravité)}** rollt bis nach unten.",
  "Auch einfache Dekoration auf dem Boden folgt dem Relief, wenn ein Knoten sie bewegt.",
  "Wasser hält niemanden auf und niemand ertrinkt. Um zu reagieren, wenn der Spieler hineingeht, setze einen {N:Cube} hinein, mit **{N:Décor (traversable)}** und Deckkraft 0, und nimm den Knoten **{N:Quand se touchent}**.",
 ]),
 ('h2', "Eine Landschaft behalten und wiederverwenden", 'maps'),
 ('img', 'terrain_5.jpg', "Der Reiter {N:Réglages}: Name der Karte, Größe des Geländes und Ansichten"),
 ('p', "Schreibe in **{N:Réglages}** einen Namen und tippe auf **{N:Enregistrer}**: Deine Landschaft liegt dann in den Assets, Ordner **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}**: setzt eine gespeicherte Karte in die offene Szene. Es ist eine Kopie: Änderst du die Szene, ändert sich die Karte nicht.",
  "**{N:Taille du terrain}**: 100, 200 oder 300 m Seitenlänge. Je größer, desto weniger fein ist das Relief.",
  "**{N:Partager}** in den Assets: schickt deine Karte an jemanden, der sie mit **{N:Importer...}** öffnet.",
 ]),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Das Werkzeug öffnet sich nicht**: Es braucht eine 3D-Szene.",
  "**Das Spiel ruckelt**: Nimm weniger Pflanzen und entferne das Häkchen bei **{N:Ombres des plantes}** in **{N:Réglages}**.",
  "**Ein Objekt steckt im Boden oder schwebt**: Wähle es und ändere seine Position **Y** (die Höhe).",
  "**Mein Finger bewegt die Ansicht, statt zu malen**: Der Knopf **{N:Vue}** ist an, tippe darauf.",
 ]),
 ('h2', "Weiter geht es", 'plus'),
 ('p', "Lies auch [Mit dem Raster bauen](guide:grille), [Kamera einer 3D-Szene](guide:camera-3d) und [Ein Auto machen](guide:voiture): Es fährt sehr gut durch die Hügel."),
]
