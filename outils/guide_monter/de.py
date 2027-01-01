TITRE = 'In YopNext in ein Fahrzeug ein- und aussteigen'
MENU = 'In ein Fahrzeug einsteigen (3D)'
SOUS_TITRE = 'Anleitung · mit Screenshots'
DESCRIPTION = 'Deine Figur läuft, steigt in ein Auto oder auf ein Schwebebike, fährt und steigt wieder aus, in YopNext: das Kästchen zum Ankreuzen, der sichtbare Fahrer, die Buttons und die Knoten.'
DEPUIS = 'ℹ️ Für YopNext, ab Version 319. Die Screenshots sind auf Französisch.'
PIED = 'YopNext · In ein Fahrzeug einsteigen (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Ganz ohne Knoten', 'simple'),
 ('ol', [
  'Tippe in einer 3D-Szene auf **{N:+ Ajouter...}** und füge **{N:Chevalier animé}** hinzu, dann **{N:Voiture}** oder **{N:Moto volante}**.',
  'Wähle das Fahrzeug. Tippe in **{N:Réglages}**, Bereich **{N:Comportement}**, auf **{N:Réglages...}**.',
  'Kreuze **{N:On peut monter dedans}** an.',
  'Tippe auf **{N:▶  Jouer}**. Geh mit deiner Figur zum Fahrzeug: Der Button **{N:Monter (véhicule)|Monter}** erscheint. Am Steuer wird er zu **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Neben dem Laster: Der Button {N:Monter (véhicule)|Monter} erscheint'),
 ('p', 'Buttons und Kamera wechseln von selbst von der Figur zum Fahrzeug. Solange niemand drin ist, wartet es geparkt mit ausgeschaltetem Motor. Am PC: die Taste E.'),

 ('h2', 'Den Fahrer sehen', 'conducteur'),
 ('p', 'Die Einstellung **{N:Conducteur}** bietet **{N:Caché}** (die Figur verschwindet im Fahrzeug) oder **{N:Visible}** (man sieht sie darauf sitzen, für ein Motorrad oder ein Kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. Der Ritter sitzt auf dem Bike'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: setzt die Figur auf ihrem Sitz höher oder tiefer.',
  '**{N:Siège avant (m)}**: schiebt sie nach vorn, mit einer negativen Zahl nach hinten.',
 ]),
 ('tip', 'Deine Figur setzt sich, wenn ihr 3D-Modell eine Animation hat, deren Name mit `Sit` beginnt. Der mitgelieferte Ritter hat eine. Sonst bleibt sie stehen.'),

 ('h2', 'Dein eigener Button', 'bouton'),
 ('p', "Füge in deiner HUD-Szene einen **{N:Bouton d'action}** hinzu und wähle **{N:Monter / descendre (véhicule)|Monter / descendre}** bei **{N:Ce bouton fait}**. Er ersetzt den mitgelieferten Button."),
 ('p', 'Deine anderen Buttons zeigen sich nur, wenn sie gebraucht werden: die Pedale am Steuer, der Sprung zu Fuß.'),

 ('h2', 'Mit Knoten', 'noeuds'),
 ('p', 'Der Knoten **{N:Quand on monte / descend (3D)}** startet in diesem Moment, was du willst: eine Nachricht, ein Geräusch, eine Musik.'),
 ('img', 'monter/{langue}/monte.png', 'Eine Nachricht, wenn die Figur ins Auto steigt'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: Wähle das Fahrzeug, dann **{N:On monte}** oder **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: lässt eine Figur ein- oder aussteigen. **{N:L'un ou l'autre}**: Sie steigt aus, wenn sie drin ist, sonst steigt sie ein.",
  '**{N:Si est dans un véhicule (3D)}**: zwei Ausgänge, ja und nein. Beispiel: Die Wache greift keinen Spieler im Auto an.',
 ]),
 ('p', 'Mit **{N:Monter (de loin)}** steigt die Figur sogar vom anderen Ende der Szene ein. Beispiel: das Auto antippen, um einzusteigen.'),
 ('img', 'monter/{langue}/toucher.png', 'Das Auto antippen genügt zum Einsteigen'),

 ('h2', 'Wenn es nicht klappt', 'souci'),
 ('ul', [
  '**Kein Button**: Geh näher heran und prüfe, ob das Kästchen angekreuzt ist.',
  '**Immer noch kein Button**: Deine Figur muss auf **{N:Personnage (joystick, saut)}** stehen, und ihre **{N:Commandes}** nicht auf **{N:Aucune}**.',
  '**Das Auto fährt ohne mich los**: Das Kästchen **{N:On peut monter dedans}** ist nicht angekreuzt.',
  '**Das geparkte Bike behält seinen Fahrer**: Es stammt aus einer älteren Version. Lösche seine Datei in **{N:Assets}** und füge es neu hinzu.',
  '**Nichts davon in 2D**: Fahrzeuge gibt es nur in einer 3D-Szene.',
 ]),

 ('h2', 'Wie es weitergeht', 'plus'),
 ('p', 'Öffne in **{N:Exemples}** „In ein Fahrzeug einsteigen“: ein Ritter, ein Laster und ein Schwebebike. Lies auch [Ein Auto bauen](guide:voiture) und [Ein Schwebebike bauen](guide:vaisseau).'),
]
