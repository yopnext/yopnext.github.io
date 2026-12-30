"""Guide « tableaux » (YopNext), langue : de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Datentabellen in YopNext"
MENU = "Datentabellen"
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = "Monster, Waffen oder die Preise eines Ladens in einer Tabelle ordnen und im Spiel mit den Knoten von YopNext benutzen."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 304. Die Screenshots sind auf Französisch."
PIED = "YopNext · Datentabellen"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Eine Tabelle bewahrt Angaben geordnet auf: eine Zeile pro Monster, eine Spalte pro Eigenschaft (Leben, Angriff...). Du änderst eine Zahl an einer einzigen Stelle, und das ganze Spiel folgt. Sehr praktisch für Gegner, Waffen, einen Laden oder ein Quiz."),
 ('img', 'tableaux_1.jpg', "Das Beispiel „Monster“ von YopNext: 5 Monster, 7 Spalten"),
 ('h2', "Eine Tabelle anlegen", 'creer'),
 ('ol', [
  "Tippe auf **{N:Outils}** → **{N:Tableaux de données...}** und dann auf **{N:+ Nouveau tableau}**. Zum Üben tippe lieber auf **{N:Créer l'exemple « Monstres »}**.",
  "Tippe oben rechts auf das **+**, um eine Spalte hinzuzufügen. Gib ihr einen Namen und eine Art: **{N:Texte}**, **{N:Nombre}** oder **{N:Oui / Non}**.",
  "Tippe unten auf **{N:+ Ajouter une ligne}** für jedes Monster oder jeden Gegenstand.",
  "Tippe auf ein Feld, um hineinzuschreiben, und auf **{N:Terminé}**, wenn alles ausgefüllt ist.",
 ]),
 ('img', 'tableaux_2.jpg', "Tipp auf den Namen einer Spalte: Name und Art ändern oder die Spalte löschen"),
 ('tip', "Tippe auf den Namen einer Zeile, um sie zu kopieren, nach oben oder unten zu schieben oder zu löschen."),
 ('h2', "Einem Monster seine Werte geben", 'remplir'),
 ('p', "Am einfachsten: Ein Knoten füllt alle Variablen des Objekts auf einmal."),
 ('ol', [
  "Wähle dein Monster und gib ihm Objektvariablen mit **denselben Namen wie die Spalten**: „life“, „attack“. Alles steht in [Variablen](guide:variables).",
  "Setze den Knoten **{N:Remplir depuis le tableau}**: Wähle das Monster und die Tabelle und schreibe den Namen der Zeile.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "Das Monster bekommt Leben und Angriff vom Orc: 30 und 6"),
 ('tip', "Großbuchstaben und Akzente zählen nicht: Die Spalte „Life“ füllt die Variable „life“."),
 ('h2', "Ein zufälliges Monster", 'hasard'),
 ('p', "Statt des Namens nimmt die Zeile auch eine Nummer an: 1 ist die erste. Tippe auf die grüne Raute von **{N:Ligne}** und verbinde **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Bei 3 Zeilen in der Tabelle: eine Zahl von 1 bis 3"),
 ('h2', "Ein einzelnes Feld lesen", 'lire'),
 ('p', "Der grüne Knoten **{N:Case du tableau}** gibt ein Feld: Schreibe Zeile und Spalte. Er lässt sich mit jedem Feld eines anderen Knotens verbinden."),
 ('img', 'tableaux/{langue}/lire.png', "Die Variable „price“ bekommt den Preis des Schwerts: 50"),
 ('h2', "Die ganze Tabelle zeigen: ein Laden", 'liste'),
 ('p', "Der Knoten **{N:Pour chaque ligne}** macht dasselbe für jede Zeile noch einmal. Du brauchst die Tabelle „Shop“ (Name, price) und ein Objekt {N:Texte} namens „row“ außerhalb des Bildschirms: Es ist die Vorlage."),
 ('img', 'tableaux_3.jpg', "Das Ergebnis im Spiel: eine Textzeile pro Artikel"),
 ('img', 'tableaux/{langue}/boutique.png', "Das ganze Rezept"),
 ('ol', [
  "**{N:Pour chaque ligne}**: Der obere Ausgang läuft einmal pro Artikel.",
  "**{N:Créer une copie à}**: eine Kopie des Textes. **{N:Numéro en cours}** × -1 setzt sie jedes Mal 1 Meter tiefer.",
  "**{N:Modifier le texte}** von **{N:L'objet concerné}** (der Kopie): **{N:Élément en cours}** gibt den Namen der Zeile, „Sword“.",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** fügt den Preis hinzu.",
 ]),
 ('tip', "Füge der Tabelle einen Artikel hinzu: Er erscheint im Laden, ohne dass du die Knoten anfasst."),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Das Monster behält seine alten Werte**: Die Variable heißt nicht wie die Spalte, oder sie ist eine Spielvariable. Du brauchst eine Variable **des Objekts**.",
  "**Es passiert nichts, oder es ist leer**: Der Name der Zeile ist nicht wie in der Tabelle geschrieben. Achte auf Leerzeichen.",
  "**Alle Zeilen stehen an derselben Stelle**: Verbinde die Rechnung mit **Y**, nicht mit X.",
  "**Ich will ein Feld im Spiel ändern**: Eine Tabelle ändert sich beim Spielen nicht. Kopiere den Wert in eine Variable und ändere die Variable.",
 ]),
 ('h2', "Weiter geht es", 'plus'),
 ('p', "Öffne unter **{N:Exemples}** „Das Bestiarium“: Fünf Monster kommen aus einer Tabelle, mit Farbe, Größe und Schrei. Lies auch [Variablen](guide:variables)."),
]
