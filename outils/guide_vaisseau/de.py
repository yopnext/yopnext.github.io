TITRE = 'Ein Schwebebike zum Fahren in YopNext bauen'
MENU = 'Ein Schwebebike bauen (3D)'
SOUS_TITRE = 'Anleitung · mit Screenshots'
DESCRIPTION = 'Ein Schwebebike oder ein 3D-Gleiter, der über dem Boden schwebt, den Hängen folgt und sich in YopNext in die Kurven legt: Steuerung, Einstellungen, Turbo und Knoten.'
DEPUIS = 'ℹ️ Für YopNext, ab Version 318. Die Screenshots sind auf Französisch.'
PIED = 'YopNext · Ein Schwebebike bauen (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Das fertige Bike', 'prete'),
 ('ol', [
  'Tippe in einer 3D-Szene auf **{N:+ Ajouter...}**, dann auf **{N:Moto volante}**.',
  'Tippe auf **{N:▶  Jouer}**. Es schwebt **ohne einen einzigen Knoten**, und die Kamera folgt ihm.',
 ]),
 ('img', 'vaisseau_1.jpg', 'Das Spiel „Wüstenbikes“, das du unter {N:Exemples} öffnen kannst'),

 ('h2', 'Fahren', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: Es fährt vorwärts. **{N:Freiner}**: Es wird langsamer, fährt aber nie rückwärts.',
  '**{N:Reculer}**: ein eigener Button, um freizukommen.',
  '**<** und **>**: Es lenkt und neigt sich. Rutscht dein Finger neben den Button, lenkt es weiter, bis du ihn hebst.',
  'Am PC: die Pfeiltasten.',
 ]),
 ('p', 'Es folgt den Hängen von selbst und überschlägt sich nie. Eine zu steile Felswand hält es auf.'),

 ('h2', 'Die Einstellungen', 'reglages'),
 ('p', 'Wähle das Bike. Tippe in **{N:Réglages}**, Bereich **{N:Comportement}**, auf **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'Die Bewegungsart {N:Vaisseau} und ihre Einstellungen'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: der Abstand zwischen Boden und Bike.',
  '**{N:Penche (°)}**: wie weit es sich in die Kurven legt. 0 = es bleibt gerade.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** und **{N:Freins}**: Je größer die Zahl, desto schneller fährt es, startet es oder hält es an.',
  '**{N:Adhérence (%)}**: Je kleiner die Zahl, desto mehr rutscht es in den Kurven zur Seite.',
 ]),
 ('tip', 'Die **{N:Commandes}** sind dieselben wie beim Auto: Buttons, Joystick oder Gerät neigen. Lies [Ein Auto bauen](guide:voiture#reglages).'),

 ('h2', 'Mit deinem eigenen 3D-Modell', 'modele'),
 ('p', 'Importiere dein Modell und setze es in die Szene. Wähle in **{N:Réglages}**, Bereich **{N:Comportement}**, **{N:Vaisseau}**. Das klappt mit einem Bike, einem Raumschiff, einem fliegenden Teppich...'),

 ('h2', 'Der Turbo', 'turbo'),
 ('p', 'Lege ein Objekt auf die Strecke, zum Beispiel einen Pfeil, und gib ihm den Tag `turbo`. Füge dann diese zwei Knoten hinzu:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'Das Bike berührt einen Pfeil: 1,3 Sekunden lang 45 km/h mehr'),
 ('p', 'Der Knoten **{N:Turbo (véhicule 3D)}** funktioniert auch mit einem Auto. Bremsen beendet die Wirkung.'),

 ('h2', 'Das Bike mit Knoten steuern', 'commander'),
 ('p', 'Der Knoten **{N:Commander le véhicule (3D)}** fährt anstelle des Spielers. Beispiel: Das Bike wartet 3 Sekunden, bevor es losfährt.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Ein stehender Start, wie in einem echten Rennen'),
 ('ul', [
  "**{N:L'arrêter}**: Es bremst und reagiert nicht mehr. **{N:Laisser conduire}**: Der Spieler übernimmt wieder.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: für eine Filmszene oder einen eigenen Fahrer.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: nur die Lenkung.',
  '**{N:Remettre sur la piste}**: Es wird in die Mitte der Strecke zurückgesetzt, stehend und in der richtigen Richtung.',
 ]),
 ('att', 'Ein Befehl gilt bis **{N:Laisser conduire}**. Kann der Spieler nicht mehr fahren, fehlt dieser Knoten.'),
 ('p', 'Deine Figur kann auch auf das Bike auf- und absteigen (Version 319): Lies [In ein Fahrzeug einsteigen](guide:monter).'),

 ('h2', 'Wenn es nicht klappt', 'souci'),
 ('ul', [
  '**{N:Vaisseau} steht nicht in der Liste**: Das gibt es nur in einer 3D-Szene.',
  '**Es fährt rückwärts, wenn ich Gas gebe**: Die Vorderseite deines Modells ist auf der falschen Seite. Drehe es in einem 3D-Programm um oder nimm ein anderes.',
  '**Es fährt durch eine Wand**: Stelle die Wand auf **{N:Solide (ne bouge pas)}**.',
  '**Der Turbo macht nichts**: Der Tag des Objekts und der im Knoten müssen gleich geschrieben sein.',
 ]),

 ('h2', 'Wie es weitergeht', 'plus'),
 ('p', 'Füge Gegner hinzu: [Ein Rennen bauen](guide:course). Zeichne eigene Buttons und setze sie an den Bildschirmrand: [Buttons und Oberfläche](guide:interface#hud). Zeichne die Wüste: [3D-Gelände](guide:terrain).'),
]
