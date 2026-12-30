"""Guide « Un décor en parallaxe » (YopNext), langue de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Ein Hintergrund mit Parallaxe"
MENU = "Parallaxe-Hintergrund"
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = "Einem 2D-Hintergrund in YopNext Tiefe geben: Die Berge sind unscharf und bewegen sich langsam, der Boden zieht schnell vorbei. Zwei Regler, kein Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 303."
PIED = "YopNext · Parallaxe-Hintergrund"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Schau aus einem Zugfenster: Die Bäume rasen vorbei, die Berge bewegen sich kaum. Ein Hintergrund mit **Parallaxe** macht dasselbe, und dein 2D-Spiel bekommt sofort Tiefe. Etwas Unschärfe in der Ferne verstärkt die Wirkung."),
 ('img', 'parallaxe_1.jpg', "Derselbe Hintergrund im Spiel: Berge und Blätter sind unscharf, der Held ist scharf"),
 ('h2', "1. Die Bilder vorbereiten", 'images'),
 ('ol', [
  "Du brauchst ein Bild pro Ebene: Himmel, Berge, Hügel, Boden... Außer beim Himmel muss der Bildhintergrund durchsichtig sein.",
  "Setze sie in die Szene und ordne sie mit **Z**: Die größte Zahl liegt vorne.",
  "Nimm Bilder, die breiter als der Bildschirm sind, oder setze zwei Kopien nebeneinander.",
 ]),
 ('h2', "2. Jede Ebene einstellen", 'regler'),
 ('p', "Tippe auf ein Bild und öffne **{N:Réglages}**, Teil **{N:Apparence}**. Unter der Deckkraft sind zwei Regler:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = scharfes Bild, 60 = sehr unscharf. Das Ergebnis siehst du sofort in der Szene.",
  "**{N:Défilement : %1 %}**: 0 = das Bild zieht vorbei wie der Boden, 100 = es bleibt auf dem Bildschirm stehen, wie ein Himmel. Das siehst du im Spiel.",
 ]),
 ('img', 'parallaxe_2.jpg', "Die Berge sind ausgewählt: Unschärfe 8, Scrollen 85"),
 ('h2', "Werte für den Anfang", 'valeurs'),
 ('table', ["Ebene", "Unschärfe", "Scrollen"], [
  ["Himmel", '0', '100'],
  ["Berge", '8', '85'],
  ["Hügel", '4', '60'],
  ["Bäume", '2', '30'],
  ["Boden und Held", '0', '0'],
  ["Blätter ganz vorne", '12', '0'],
 ]),
 ('tip', "Je weiter weg, desto größer beide Zahlen. Danach stellst du nach Augenmaß ein."),
 ('h2', "3. Die Kamera bewegen", 'camera'),
 ('p', "Ohne bewegte Kamera zieht nichts vorbei. Öffne **{N:Réglages de la scène...}**, Reiter **{N:Caméra}**, und wähle deinen Helden bei **{N:Suivre l'objet}**. Tippe auf **{N:▶  Jouer}** und lauf los."),
 ('h2', "Die Unschärfe im Spiel ändern", 'noeuds'),
 ('p', "Die Regler geben den Startwert. Im Spiel ändert der Knoten **{N:Flou de l'objet}** die Unschärfe und der Knoten **{N:Défilement du décor}** das Scrollen. Wenn du das Spiel anhältst, kommen deine Einstellungen zurück."),
 ('tip', "Eine Wolke kann scrollen und von selbst weiterziehen: Gib ihr die Bewegungsart **{N:Patrouille}** mit Schwerkraft 0."),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Ich sehe die Regler nicht**: Es gibt sie für ein 2D-Bild, nicht für eine Form, einen Text, einen Button oder ein 3D-Objekt.",
  "**Der Regler zum Scrollen fehlt**: Entferne den Haken bei **{N:Fixé à l'écran}**.",
  "**Nichts zieht vorbei**: Die Kamera bewegt sich nicht, siehe Schritt 3.",
  "**Man sieht den Rand eines Bildes**: Nimm ein breiteres Bild oder setze eine Kopie daneben.",
 ]),
 ('h2', "Weiter geht es", 'plus'),
 ('p', "Das Beispiel „Parallaxe-Test“ unter **{N:Exemples}** enthält diesen Hintergrund. Die anderen Einstellungen stehen in [Einstellungen eines Objekts](guide:objet) und [Einstellungen der Szene](guide:scene)."),
]
