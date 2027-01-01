TITRE = 'Ein 3D-Rennen mit Gegnern in YopNext bauen'
MENU = 'Ein Rennen bauen (3D)'
SOUS_TITRE = 'Anleitung · mit Screenshots'
DESCRIPTION = 'Eine Strecke, Gegner, die von selbst fahren, Platz, Runden und Ziel: ein komplettes 3D-Rennen in YopNext, mit wenigen Knoten.'
DEPUIS = 'ℹ️ Für YopNext, ab Version 318. Die Screenshots sind auf Französisch.'
PIED = 'YopNext · Ein Rennen bauen (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Du brauchst ein Fahrzeug: [ein Auto](guide:voiture) oder [ein Schwebebike](guide:vaisseau). Diese Anleitung fügt das Rennen hinzu.'),
 ('img', 'course_1.jpg', 'Platz, Runde, Minikarte und Tacho von „Wüstenbikes“'),

 ('h2', '1. Die Strecke', 'circuit'),
 ('ol', [
  'Setze kleine Objekte, zum Beispiel **{N:Plaque}**, in die Mitte der Strecke: etwa alle 15 Meter eines, und eines mehr in den Kurven.',
  'Gib allen denselben Tag, zum Beispiel `track`.',
  'Nimm das Häkchen bei **{N:Visible}** weg: Der Spieler sieht sie nicht, die Strecke funktioniert trotzdem.',
 ]),
 ('att', 'Setze sie **in der Reihenfolge des Rennens**: Es zählt die Reihenfolge der Liste **{N:Objets de la scène}**. Das erste ist die Startlinie, und du brauchst mindestens 3.'),

 ('h2', '2. Die Gegner', 'adversaires'),
 ('p', 'Füge ein weiteres Auto oder Bike hinzu, dann diese zwei Knoten:'),
 ('img', 'course/{langue}/rivale.png', 'Der Gegner fährt immer wieder um die Strecke'),
 ('ul', [
  'Er **fährt wirklich**: Er bremst vor den Kurven, folgt den Hügeln und kehrt auf die Strecke zurück, wenn er feststeckt.',
  '**{N:Vitesse}** ist in Metern pro Sekunde: 22 = etwa 80 km/h. Zu stark für den Spieler? Verkleinere diese Zahl.',
  'Mehrere Gegner: für jeden ein Knoten **{N:Suivre le parcours}**, mit etwas anderem Tempo.',
 ]),

 ('h2', '3. Platz und Runde', 'place'),
 ('p', 'Der grüne Knoten **{N:Course (3D)}** weiß alles über das Rennen. Hier folgt die Variable `position` dem Platz des Spielers. Zeige sie mit einem Text: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'Der Platz des Spielers, 5-mal pro Sekunde'),
 ('ul', [
  '**{N:Sa place}**: 1 = er ist Erster.',
  '**{N:Son tour}**: die aktuelle Runde, 1 am Start.',
  '**{N:Ses tours finis}**: 0 am Start.',
  '**{N:Combien de concurrents}**: Der Spieler zählt mit.',
  '**{N:Distance à la piste (m)}**: um zu wissen, ob er die Strecke verlassen hat.',
 ]),
 ('tip', 'Abkürzen bringt nichts: Man muss an allen Punkten vorbei. Füge in deine HUD-Szene auch **{N:Mini-carte}** und **{N:Compteur de vitesse}** ein.'),

 ('h2', '4. Das Ziel', 'arrivee'),
 ('p', 'Das Ereignis **{N:Quand un tour est fini}** startet bei jedem Überfahren der Linie. Nach 3 Runden ist das Rennen vorbei:'),
 ('img', 'course/{langue}/arrivee.png', 'Nach 3 Runden: eine Nachricht, und das Bike hält an'),
 ('p', 'Um zu wissen, ob er gewonnen hat, schau in diesem Moment auf **{N:Sa place}**.'),

 ('h2', '5. Der Spieler verlässt die Strecke', 'piste'),
 ('p', 'Jede Sekunde prüfen wir, ob er weit weg ist. Ab 20 Metern setzen wir ihn zurück auf die Strecke:'),
 ('img', 'course/{langue}/piste.png', 'In der Wüste verirrt? Zurück auf die Strecke'),

 ('h2', 'Wenn es nicht klappt', 'souci'),
 ('ul', [
  '**Der Platz bleibt bei 0**: Du brauchst mindestens einen Gegner mit **{N:Suivre le parcours}**, eingestellt auf **{N:Course (en boucle)}** oder **{N:Course avec dépassements (en boucle)}**.',
  '**Die Gegner fahren irgendwohin**: Die Punkte sind nicht in der richtigen Reihenfolge. Sieh dir die Liste **{N:Objets de la scène}** an.',
  '**Ein Gegner schneidet eine Kurve**: Füge einen Punkt in der Mitte der Kurve hinzu.',
 ]),

 ('h2', 'Wie es weitergeht', 'plus'),
 ('p', 'Öffne in **{N:Exemples}** „Wüstenbikes“: 3 Runden gegen 3 Gegner, ein Countdown, Turbos und eigene Buttons. Alles ist mit Knoten gemacht. Lies auch [Kamera einer 3D-Szene](guide:camera-3d) und [Motor, Staub und Reifenspuren](guide:objet#moteur).'),
]
