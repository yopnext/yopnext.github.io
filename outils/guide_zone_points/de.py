"""Guide « Zone à plusieurs points » (YopNext), langue de. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Eine Zone mit mehreren Punkten zeichnen'
MENU = 'Zone mit mehreren Punkten'
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = 'Zeichne in YopNext mit dem Finger eine unsichtbare Mauer, das Ufer eines Sees oder den Rand deines Levels: Betreten verboten, Verlassen verboten oder nur Erkennung. Und ein Knopf zeigt alles, was in der Szene blockiert.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 307."
PIED = 'YopNext · Zone mit mehreren Punkten'
BLOCS = [
 ('h2', 'Wozu das gut ist', 'but'),
 ('p', 'Eine unsichtbare Mauer, das Ufer eines Sees, eine Klippe, der Rand deines ganzen Levels: Die **Zone mit mehreren Punkten** zeichnest du mit dem Finger direkt in die Szene, in jeder Form. Im Spiel ist sie unsichtbar.'),
 ('h2', '1. Die Zone zeichnen', 'dessiner'),
 ('ol', ['Tippe in einer 2D-Szene auf **{N:+ Ajouter...}**, dann auf **{N:Zone à plusieurs points}**.', 'In der Mitte des Bildschirms erscheint ein Rechteck mit 4 Punkten: Ziehe seine Punkte, um ihm deine Form zu geben.', 'Lieber von vorn anfangen? Tippe auf **{N:Tout effacer}**, dann in die Szene: Jedes Tippen setzt einen Punkt, und das Antippen des ersten Punkts schließt den Umriss.']),
 ('img', 'zone_points_0.jpg', 'Die Zone kommt als Rechteck: Jetzt nur noch die Punkte verschieben'),
 ('tip', 'Mit zwei Fingern verschiebst du die Ansicht, ohne einen Punkt zu setzen.'),
 ('h2', '2. Wählen, was sie tut', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (rot): Niemand kann hinein. Für eine Mauer, einen Felsen, einen See.", '**{N:Interdit de sortir}** (blau): Was drin ist, kommt nicht mehr hinaus. Für den Rand eines Levels oder einer Arena.', '**{N:Ne bloque pas}** (grün): Man geht hindurch, aber sie merkt, wenn man sie berührt.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: Der Schatten liegt auf der Seite, auf die man nicht gehen kann'),
 ('h2', '3. Die Form ändern', 'changer'),
 ('ul', ['Ziehe einen Punkt, um ihn zu verschieben.', 'Ziehe ein kleines **+**, um dort einen Punkt hinzuzufügen.', 'Tippe auf einen Punkt (er wird weiß), dann auf **{N:Enlever le point}**.', 'Ein Fehler? Die Pfeile **↶** und **↷** oben am Bildschirm.', '**{N:Fini}** legt die Zone ab. Zurück zu ihr: antippen, dann **{N:Modifier les points...}** im Fenster **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', 'Die kleinen + fügen einen Punkt hinzu; der weiße Punkt wurde zuletzt berührt'),
 ('att', 'Kreuzt sich der Umriss, warnt YopNext in Orange: Solange er sich kreuzt, blockiert die Zone nichts.'),
 ('h2', '4. Reagieren, wenn sie berührt wird', 'noeuds'),
 ('p', 'Der Knoten **{N:Quand se touchent}** funktioniert mit allen drei Arten: Wähle deinen Helden und die Zone. Bei **{N:Interdit de sortir}** löst er aus, wenn der Held den Rand erreicht.'),
 ('h2', '5. Sehen, was blockiert', 'voir'),
 ('p', 'Dein Held bleibt ohne Grund stehen? Tippe in der oberen Leiste auf den Knopf mit der kleinen Ziegelmauer: Alles, was die Figuren aufhält, wird rot umrandet, auch Unsichtbares oder Durchsichtiges. Tippe erneut, um es auszuschalten.'),
 ('img', 'zone_points_4.jpg', 'In Rot: alles Feste in der Szene'),
 ('h2', 'Gut zu wissen', 'savoir'),
 ('ul', ['Die Zone ist ein Objekt der Liste: Du kannst sie verschieben, vergrößern, drehen, duplizieren.', 'Um sie mit dem Finger auszuwählen, tippe auf ihre Zeichnung: das Innere, oder den Rand bei **{N:Interdit de sortir}**.', 'Nur in 2D-Szenen.']),
 ('h2', 'Mehr dazu', 'plus'),
 ('p', 'Für die Form eines einzelnen Bildes stelle lieber seine [Kontaktzone](guide:zone) ein. Die Arten der Bewegung: [das Verhalten](guide:comportement).'),
]
