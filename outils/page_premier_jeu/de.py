"""Page pour débutants « Créer un jeu Android sans programmer », langue : de (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Android-Spiel erstellen ohne Programmieren: dein erstes Spiel, Schritt für Schritt"
MENU = "Dein erstes Android-Spiel erstellen"
SOUS_TITRE = "Anleitung für Anfänger · keine Vorkenntnisse · kostenlos"
DESCRIPTION = "Erstelle ein echtes kleines Android-Spiel ohne Code, direkt auf Tablet oder Handy: ein Held, der läuft und springt, Münzen, Punkte und am Ende deine eigene APK."
DEPUIS = "Wir benutzen **YopNext**, eine kostenlose Spiele-Engine für Android (ab Version 8) und Windows-PCs. [YopNext herunterladen](accueil:essai)"
PIED = "YopNext · Dein erstes Spiel erstellen"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "Dieses Spiel wirst du erstellen: Ein Wichtel läuft, springt und schnappt sich 3 Münzen"),
 ("p", "Ja, man kann ein Android-Spiel **ohne Programmierkenntnisse** erstellen, sogar **ohne Computer**. In YopNext stellst du Objekte in eine Szene und verbindest dann kleine Karten, die **Knoten**, um zu sagen, was passiert: „Wenn der Wichtel eine Münze berührt, verschwindet die Münze.“"),
 ("p", "Am Ende dieser Seite hast du ein komplettes kleines Spiel, das du auf deinem Handy installieren und deinen Freunden geben kannst."),

 ("h2", "1. Das Projekt erstellen", "projet"),
 ("ol", [
  "Installiere YopNext über den [Download-Knopf](accueil:essai) und öffne es.",
  "Tippe auf **{N:+ Créer un projet...}** und schreibe den Namen deines Spiels.",
  "Lass **2D** und **{N:Paysage (couché)}** stehen und tippe auf **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Ein neues 2D-Projekt"),
 ("p", "Der **gelbe Rahmen** zeigt, was der Spieler sehen wird. Deine Arbeit wird automatisch gespeichert."),

 ("h2", "2. Den Boden hinzufügen", "sol"),
 ("ol", [
  "Tippe auf **{N:+ Ajouter...}**, dann auf **{N:Formes de base}**, **{N:Carré}** und **{N:Ajouter}**.",
  "Tippe rechts in **{N:Réglages}** auf die kleine **Kette** neben **{N:Largeur, hauteur}**, um sie auszuschalten: Breite und Höhe lassen sich dann getrennt einstellen.",
  "Schreibe diese Zahlen: X = `0`, Y = `-4`, Breite = `16`, Höhe = `1`.",
  "Scrolle in **{N:Réglages}** etwas nach unten, tippe auf **{N:Couleur}** und wähle ein Grün.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "Der Boden füllt den unteren Teil des gelben Rahmens"),
 ("tip", "Ein Quadrat ist schon auf **{N:Solide (ne bouge pas)}** eingestellt: Der Held kann darauf laufen. Abstände sind in Metern, und der Punkt 0, 0 liegt in der Mitte des Rahmens."),

 ("h2", "3. Den Helden hinzufügen", "heros"),
 ("ol", [
  "Tippe auf **{N:+ Ajouter...}**, dann auf **{N:Formes de base}**, **{N:Image}** und **{N:Ajouter}**. Unten öffnet sich eine Leiste.",
  "Wähle im Menü der Leiste **{N:Images fournies}**, tippe auf **{N:Lutin}** und schließe die Leiste mit dem Kreuz.",
  "Setze ihn an seinen Platz: X = `-5`, Y = `-2.9`.",
  "Scrolle in **{N:Réglages}** bis **{N:Comportement}**. Tippe auf **{N:Tombe (gravité)}** und wähle **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Eine einzige Auswahl, und der Wichtel kann laufen und springen"),
 ("p", "Tippe oben rechts auf **{N:▶  Jouer}**. Die Knöpfe **<**, **>** und **{N:Saut}** sind schon da: Dein Wichtel läuft und springt! Tippe auf **{N:Arrêter}**, um zurückzukommen."),
 ("tip", "Hast du eigene Zeichnungen? Wähle **{N:Mes images}** im selben Menü."),

 ("h2", "4. Drei Münzen hinzufügen", "pieces"),
 ("ol", [
  "Füge eine **{N:Pièce}** hinzu, genau wie den Wichtel.",
  "Schreibe ganz oben in **{N:Réglages}** in das Feld **{N:Tag}** das Wort `coin`. Ein Tag ist ein Etikett: Es sagt dem Spiel, dass dieses Objekt eine Münze ist.",
  "Stelle die Breite auf `1` und setze sie an ihren Platz: X = `-1`, Y = `-2`.",
  "Tippe auf **{N:Dupliquer}**: Die Kopie hat schon denselben Tag. Ihr Platz: X = `2`, Y = `-1.5`. Für diese Münze muss man springen.",
  "Tippe noch einmal auf **{N:Dupliquer}**: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "Alle drei Münzen haben denselben Tag: coin (die dritte ist rechts vom Fenster verdeckt)"),

 ("h2", "5. Die Punkte anzeigen", "score"),
 ("p", "Die Punkte sind eine Zahl, die sich das Spiel merken muss. Sie kommt in eine **Variable**: eine Schachtel mit einem Namen."),
 ("ol", [
  "Tippe links auf **{N:Variables...}**, dann auf **{N:+ Variable}**.",
  "Schreibe den Namen `score`, ändere sonst nichts und tippe auf **{N:Valider}**. Schließe das Fenster.",
  "Tippe auf **{N:+ Ajouter...}**, dann auf **{N:Textes}**, **{N:Texte}** und **{N:Ajouter}**. Setze den Text nach oben: X = `0`, Y = `3.5`.",
  "Schreibe in das Feld **{N:Le texte}**: `Punkte: {score}`.",
 ]),
 ("tip", "Im Spiel wird `{score}` automatisch durch die Zahl ersetzt. Vergiss die geschweiften Klammern { } nicht."),

 ("h2", "6. Die Münzen mit 3 Knoten einsammeln", "noeuds"),
 ("p", "Hier würden andere Code schreiben. Du verbindest einfach drei Karten. Tippe oben auf **{N:Nœuds}**."),
 ("img", "premier_jeu/{langue}/5.jpg", "„Wenn der Wichtel eine Münze berührt, die Münze zerstören und 1 Punkt dazuzählen“"),
 ("ol", [
  "Tippe auf das große **+**, dann auf **{N:Quand touche un tag}** unter **{N:Événements}**. Wähle auf der Karte **{N:Lutin}**; tippe auf das Feld **{N:Tag}**, dann in der Liste auf **coin**, und schließe mit dem Kreuz.",
  "Lege den Finger auf den kleinen Pfeil rechts an der Karte, ziehe die Leitung nach rechts und lass an einer leeren Stelle los. Das Menü öffnet sich: Wähle **{N:Objets}**, dann **{N:Détruire}**. Die beiden Karten sind schon verbunden!",
  "Wähle auf **{N:Détruire}** die Zeile **{N:L'objet concerné}**: Das ist die Münze, die gerade berührt wurde.",
  "Ziehe eine Leitung von **{N:Détruire}**: **{N:Variables}**, dann **{N:Ajouter à variable}**. Die Karte zählt schon 1 zu **score** dazu.",
 ]),
 ("p", "Tippe auf **{N:▶  Jouer}**: Die Münzen verschwinden und die Punkte steigen."),

 ("h2", "7. „Gewonnen!“ anzeigen", "gagne"),
 ("ol", [
  "Ziehe eine Leitung von **{N:Ajouter à variable}**: **{N:Conditions}**, dann **{N:Si variable}**.",
  "Lass **score** und **{N:est au moins}** stehen und ersetze `0` durch `3`.",
  "Ziehe eine Leitung vom Ausgang **{N:oui}**: **{N:Affichage et sons}**, dann **{N:Afficher}**. Schreibe `Gewonnen!` in das Feld.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Wenn es mindestens 3 Punkte sind, „Gewonnen!“ anzeigen"),

 ("h2", "8. Ein blauer Himmel", "ciel"),
 ("p", "Geh zurück zu **{N:Scène}**, tippe auf **{N:Réglages de la scène...}**, auf den Reiter **{N:Ambiance}** und neben **{N:Fond pendant le jeu}** auf **{N:Changer}**. Wähle ein Blau."),
 ("img", "premier_jeu/{langue}/8.jpg", "Drei Münzen: gewonnen!"),

 ("h2", "9. Die APK deines Spiels erstellen", "apk"),
 ("p", "Eine **APK** ist die Datei, mit der man ein Spiel auf Android installiert. YopNext erstellt sie direkt auf deinem Tablet oder Handy, ohne Computer."),
 ("ol", [
  "Tippe auf **{N:Projet}**, dann auf **{N:Publier le jeu (APK, page web)...}**",
  "Prüfe den Namen des Spiels und tippe auf **{N:Exporter le jeu en APK (Android)}**. Wähle, wo die Datei gespeichert wird.",
  "Öffne die Datei, um dein Spiel zu installieren. Android fragt nach einer Erlaubnis: Das ist normal bei einem Spiel, das nicht aus dem Play Store kommt.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "Eine APK für Android oder eine Webseite, die sich überall öffnen lässt"),
 ("tip", "Arbeitest du am PC? Die APK wird auf einem Android-Gerät erstellt: [Bring dein Projekt von einem Gerät zum anderen](guide:pc#passer). Der PC kann ein Windows-Spiel (.exe) oder eine Webseite erstellen."),

 ("h2", "Häufige Fragen", "questions"),
 ("ul", [
  "**Ist das wirklich kostenlos?** Ja, YopNext lässt sich kostenlos herunterladen und enthält keine Werbung.",
  "**Brauche ich einen Computer?** Nein. Diese ganze Anleitung geht mit dem Finger, auf Tablet oder Handy.",
  "**Kann ich ein 3D-Spiel machen?** Ja, mit denselben Knoten: Wähle am Anfang **3D** statt 2D.",
  "**Wie gebe ich mein Spiel einem Freund?** Schick ihm die APK-Datei: Zum Spielen braucht er YopNext nicht.",
  "**Kann ich das Spiel bei Google Play veröffentlichen?** Nicht direkt: Google Play verlangt ein anderes Format, AAB, das YopNext noch nicht erstellt. Du kannst die APK oder die Webseite teilen.",
 ]),

 ("h2", "Und jetzt?", "suite"),
 ("ul", [
  "Füge einen Gegner, Leben, ein zweites Level oder Musik hinzu: Jede Idee hat ihre Mini-Karte in [Die Grundlagen mit Knoten](guide:bases).",
  "Male eine richtige Kulisse mit dem Finger: [Eine Kulisse malen (2D)](guide:pinceau-2d).",
  "Stelle Tempo und Sprung des Wichtels ein: [Das Verhalten eines Objekts](guide:comportement).",
  "Öffne ein fertiges Spiel und schau, wie es funktioniert: Reiter **{N:Exemples}** auf dem [Startbildschirm](guide:accueil).",
 ]),
]
