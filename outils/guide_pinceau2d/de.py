"""Guide « Peindre un décor (2D) » (YopNext), langue : de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Eine Kulisse in 2D malen in YopNext: Pinsel, Rechteck und Radierer"
MENU = "Eine Kulisse malen (2D)"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "Male die Kulisse deines 2D-Spiels in YopNext mit dem Finger: Pinsel, Rechteck und Radierer, Feld für Feld. Jedes Bild kann Hintergrund, fester Boden oder ein Objekt zum Einsammeln sein."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 328."
PIED = "YopNext · Eine Kulisse malen (2D)"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Statt die Bilder einzeln zu setzen, malst du sie mit dem Finger: ein Boden, eine Mauer oder eine Reihe Münzen in einem Zug. Und du wählst, wodurch der Held gehen kann und wodurch nicht."),

 ('h2', "Den Pinsel öffnen", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "Die Leiste unten: die Werkzeuge, dann deine Bilder"),
 ('ol', [
  "Tippe in einer 2D-Szene auf **{N:+ Ajouter...}**, dann auf **{N:Outils}**, **{N:Pinceau de décor}** und **{N:Ajouter}**.",
  "Das Raster geht an und unten am Bildschirm öffnet sich eine Leiste.",
  "Tippe auf ein Bild. Um ein neues hinzuzufügen, tippe auf die erste Kachel der Leiste.",
 ]),
 ('tip', "Ein anderer Weg: Im Fenster des Rasters gibt es den Knopf **{N:Peindre avec cette grille...}**. Wie du die Größe der Felder wählst, steht in [Das Fangraster (2D)](guide:grille-2d)."),

 ('h2', "Malen, füllen, löschen", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "Die Steinmauer entsteht während der Bewegung, mit ihrer Größe in Feldern"),
 ('ul', [
  "**{N:Pinceau}**: Tippe auf ein Feld, oder ziehe den Finger, um mehrere zu füllen.",
  "**{N:Rectangle}**: Ziehe von einer Ecke zur anderen, das ganze Innere wird gefüllt.",
  "**{N:Gomme}**: Ziehe über Gemaltes, um es zu entfernen. Was du auf andere Weise gesetzt hast, bleibt sicher.",
  "**−** und **+**: Ein großes Bild, zum Beispiel ein Baum, kann mehrere Felder einnehmen.",
 ]),
 ('tip', "Ziehe mit zwei Fingern, um die Ansicht zu bewegen, und tippe auf ↶, um den letzten Zug rückgängig zu machen."),

 ('h2', "Hintergrund, fest oder Objekt?", 'choix'),
 ('p', "Wähle vor dem Malen, was das Bild tun soll:"),
 ('ul', [
  "**{N:Décor}**: Der Held geht davor vorbei, nichts hält ihn auf. Für einen Baum, einen Busch, eine Blume.",
  "**{N:Solide}**: Der Held läuft darauf und stößt dagegen. Für einen Boden oder eine Mauer.",
  "**{N:Objet}**: Jedes Feld wird ein echtes Objekt, für eine Münze zum Einsammeln oder einen Gegner. Stelle das erste gut ein (sein Tag, sein Verhalten): Die nächsten sind Kopien davon.",
 ]),
 ('att', "**Achtung: Was du als {N:Objet} malst, kommt NICHT auf die Ebene.** Alles dazu steht unter [Die Ebenen](guide:pinceau-2d#calques)."),
 ('p', "Solange die Leiste offen ist, hat Festes einen orangen Umriss und Objekte einen violetten. Diese Farben sieht man nie im Spiel. Jedes Bild behält seine Wahl."),
 ('tip', "**Diese Wahl gilt für die nächsten Bilder, die du malst.** Stellst du den Ziegel von **{N:Décor}** auf **{N:Solide}** um, ändern sich die schon gemalten Ziegel nicht: Erst die neuen werden fest. Für die alten lies [Schon Gemaltes ändern](guide:pinceau-2d#changer)."),

 ('h2', "Schon Gemaltes ändern", 'changer'),
 ('img', 'pinceau2d_3.jpg', "Der erste Ziegel ist jetzt Hintergrund, die beiden anderen bleiben fest"),
 ('ol', [
  "Tippe in der Leiste auf das Bild, dann auf **{N:Décor}**, **{N:Solide}** oder **{N:Objet}**. In der Szene ändert sich noch nichts.",
  "Fahre mit dem Finger über die Teile, die du ändern willst: Nur diese ändern sich.",
  "Oder tippe auf **{N:Tout changer (%1)}**: Alle Teile mit diesem Bild ändern sich. Die Zahl sagt, wie viele.",
 ]),
 ('tip', "Achte auf den orangen Umriss: Verschwindet er, kann der Held jetzt durch das Teil gehen."),

 ('h2', "Mit einem Bilderbogen malen", 'planche'),
 ('p', "Ein Bogen ist ein großes Bild voller kleiner Zeichnungen: Böden, Bäume, Häuser. YopNext zerschneidet ihn von selbst."),
 ('img', 'pinceau2d_4.jpg', "Der Baum wird ganz aus dem Bogen genommen und auf die Ziegel gemalt"),
 ('ol', [
  "Tippe in der Leiste auf das Feld **{N:Planche}** und wähle dein Bild. Du kannst auch eines importieren.",
  "Der Bogen öffnet sich neben der Szene, oder über der Leiste, wenn du den Bildschirm hochkant hältst. Tippe auf eine Zeichnung: Sie wird ganz genommen, auch wenn sie mehrere Kacheln belegt.",
  "Male gleich in der Szene. Der Bogen bleibt offen, bis du auf sein Kreuz tippst.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Ein Bereich aus drei Kacheln, mit einer Geste genommen und mit einem Tippen gemalt"),
 ('ul', [
  "**Ziehe über den Bogen**: Der ganze Bereich wird genommen, als ein einziges großes Bild.",
  "**{N:Carreau}**: Passt der Zuschnitt nicht, ändere die Größe mit − und +. **{N:Écart}** hilft, wenn zwischen den Zeichnungen Platz frei ist.",
  "**{N:Garder dans le bandeau}**: Die gewählte Zeichnung kommt in die Leiste, damit du sie auch bei geschlossenem Bogen findest. **{N:Enlever du bandeau}** nimmt sie wieder heraus.",
 ]),
 ('tip', "Eine volle Kachel, etwa Erde, ist am Anfang **{N:Solide}**; ein Baum oder eine Blume ist **{N:Décor}**. Vor dem Malen kannst du etwas anderes wählen."),

 ('h2', "Die Ebenen: davor oder dahinter", 'calques'),
 ('p', "Eine Ebene ist wie eine durchsichtige Folie: Auf die eine malst du den Hintergrund, auf die andere den Boden. Pinsel, Rechteck und Radierer wirken nur auf der gewählten Ebene, ohne den anderen zu schaden."),
 ('att', "**WAS DU ALS {N:Objet} MALST, KOMMT NICHT AUF DIE EBENE.** Manche Bilder, etwa der Ball oder das Gänseblümchen, stehen von selbst auf **{N:Objet}**. Um auf die Ebene zu malen, tippe zuerst auf **{N:Décor}** oder **{N:Solide}**."),
 ('img', 'pinceau2d_7.jpg', "Als Objekt gemalt steht das Gänseblümchen für sich: Es ist nicht auf der Ebene „Sol“ (Boden), und die Meldung sagt es"),
 ('img', 'pinceau2d_6.jpg', "Das Fenster der Ebenen: Was oben in der Liste steht, liegt vorn, und der Name des Helden zeigt seinen Platz"),
 ('ol', [
  "Tippe in der Leiste auf den orangen Knopf **{N:Calque : %1}**: Die Liste öffnet sich.",
  "Tippe auf den Namen einer Ebene, um darauf zu malen. Ihr Name erscheint in der Leiste.",
  "Um eine hinzuzufügen, tippe auf **+** neben dem orangen Knopf oder auf **+ {N:Calque}** unten in der Liste.",
 ]),
 ('ul', [
  "**Das Auge**: blendet die Ebene beim Malen aus. Im Spiel ist sie trotzdem zu sehen.",
  "**Das Schloss**: schützt die Ebene, Pinsel und Radierer lassen sie in Ruhe.",
  "**▲ und ▼**: schieben die Ebene nach vorn oder nach hinten, auch im Verhältnis zum Helden.",
  "**Der Stift**: ändert ihren Namen.",
  "**Der Papierkorb**: löscht die Ebene und alles, was darauf gemalt ist. ↶ holt sie zurück.",
 ]),
 ('tip', "Das Fenster **{N:Calques}** verschiebst du am Titel und vergrößerst du an den Rändern. **−** verkleinert es, und beim nächsten Mal ist es wieder an seinem Platz."),
 ('tip', "Malst du über ein Bild derselben Ebene, wird es ersetzt. Um eine Blume vor eine Mauer zu setzen, ohne die Mauer zu löschen, male sie auf eine andere Ebene."),
 ('tip', "Um eine ganze Ebene zu verschieben, schließe die Leiste, tippe in der Liste der Objekte der Szene auf ihren Namen und ziehe sie."),

 ('h2', "Die Leiste wegräumen", 'bandeau'),
 ('ul', [
  "**Die vier Pfeile links**: Ziehe daran, um die Leiste zu verschieben. Einmal tippen schickt sie nach oben oder unten.",
  "**Der schräge Pfeil rechts**: Ziehe daran, um die Leiste zu vergrößern und mehr Bilder zu sehen. Einmal tippen geht auch.",
  "**Das Dreieck**: Sie klappt zusammen, damit du die Szene besser siehst.",
  "**Das Kreuz**: Sie schließt sich. Um später weiterzumalen, tippe in der Szene auf deine **{N:Décor peint}**, dann in den Einstellungen auf **{N:Peindre...}**.",
 ]),

 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Meine Zeichnung ist nicht auf der Ebene**: Sie ist als **{N:Objet}** gemalt. Wähle **{N:Décor}** oder **{N:Solide}** und male noch einmal.",
  "**Es wird nichts gemalt**: Die gewählte Ebene ist ausgeblendet oder geschützt. Öffne die Liste und tippe auf ihr Auge oder ihr Schloss.",
  "**Der Held fällt durch den Boden**: Der Boden hat keinen orangen Umriss. Wähle sein Bild, tippe auf **{N:Solide}**, dann auf **{N:Tout changer (%1)}**.",
  "**Der Held stößt gegen einen Baum**: Hier ist es umgekehrt, wähle **{N:Décor}** für diesen Baum.",
  "**Der Finger bewegt die Ansicht, statt zu malen**: Kein Werkzeug ist an. Tippe auf **{N:Pinceau}**.",
  "**Ich kann eine Münze nicht einsammeln**: Sie ist als Hintergrund gemalt. Wähle **{N:Objet}** und benutze den Knoten **{N:Quand se touchent}**.",
 ]),
 ('p', "In 3D hat das Raster einen eigenen Pinsel: Lies [Bauen mit dem Raster (3D)](guide:grille)."),
]
