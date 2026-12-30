"""Guide « video » (YopNext), langue : de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Ein Video ins Spiel einbauen mit YopNext"
MENU = "Video"
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = "Ein Intro, eine Filmszene oder ein Fernseher: ein Video in YopNext importieren, in die Szene setzen und mit Knoten steuern."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 304. Die Screenshots sind auf Französisch."
PIED = "YopNext · Video"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Ein Intro vor dem Menü, eine Filmszene zwischen zwei Levels, ein Fernseher in der Kulisse: Du setzt das Video wie ein Bild in eine 2D-Szene, und Knoten steuern es."),
 ('h2', "Das Video importieren und setzen", 'importer'),
 ('ol', [
  "Tippe auf **{N:Outils}** → **{N:Assets...}** und dann auf den Ordner **{N:Vidéos}**.",
  "Tippe auf **{N:Importer...}** und wähle deine Datei: MP4 oder WebM, höchstens 50 MB.",
  "Tippe auf das Video und dann auf **{N:Placer}**: Es kommt in die offene 2D-Szene. Vergrößere es mit seinen Griffen.",
 ]),
 ('h2', "Die Einstellungen", 'regler'),
 ('img', 'video_1.jpg', "In {N:Réglages}, Teil {N:Apparence}: die Einstellungen des Videos"),
 ('ul', [
  "**{N:Vidéo}**: die Datei, die abgespielt wird.",
  "**{N:Jouer au démarrage}**: {N:Oui} = es startet von allein, wenn die Szene beginnt. {N:Non} = es wartet auf einen Knoten.",
  "**{N:En boucle}**: Es beginnt endlos von vorn. Gut für einen Fernseher oder einen bewegten Hintergrund.",
  "**{N:Volume (%)}**: 0 = ohne Ton.",
 ]),
 ('tip', "Im Editor siehst du einen dunklen Bildschirm mit ▶: Das ist normal, das Video läuft nur im Spiel. Es behält seine Form: Hat das Objekt eine andere, gibt es schwarze Balken."),
 ('h2', "Ein Intro, dann das Spiel", 'intro'),
 ('p', "Mach eine Szene nur mit dem Video, groß genug für den gelben Rahmen. Lass **{N:Jouer au démarrage}** auf {N:Oui} und **{N:En boucle}** auf {N:Non}. Am Ende wechseln wir die Szene:"),
 ('img', 'video/{langue}/intro.png', "Wenn das Video zu Ende ist, beginnt das Spiel"),
 ('p', "Denk an alle, die es schon gesehen haben: Füge einen kleinen Knopf „Überspringen“ hinzu."),
 ('img', 'video/{langue}/passer.png', "Ein Knopf, um das Intro zu überspringen"),
 ('img', 'video_2.jpg', "Im Spiel: Das Video füllt den Bildschirm"),
 ('h2', "Das Video mit Knoten steuern", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Ein Knopf zum Abspielen, ein Knopf für die Pause"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était} oder {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: Das Bild bleibt, der Ton ist still.",
  "**{N:Arrêter la vidéo}**: Pause und zurück zum Anfang.",
  "**{N:Quand la vidéo est finie}**: startet, was danach kommt. Ein Video in Schleife endet nie.",
 ]),
 ('h2', "Gut zu wissen", 'savoir'),
 ('ul', [
  "Das Video gehört in eine 2D-Szene. Um es während eines 3D-Spiels zu zeigen, setze es in ein [HUD](guide:interface#hud).",
  "Es läuft auf Android und in einem Webspiel. **Auf dem PC (Windows) läuft es noch nicht.**",
  "Vier Videos können gleichzeitig laufen, nicht mehr.",
  "Ein Video macht dein Spiel um seine ganze Größe schwerer. 1280 × 720 reicht völlig.",
 ]),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Der Bildschirm bleibt schwarz**: Das Gerät kann diese Datei nicht lesen. Wandle sie in MP4 (H.264) um, in 1280 × 720.",
  "**Die Datei wird abgelehnt**: Sie ist größer als 50 MB oder weder MP4 noch WebM. Eine .mov- oder .avi-Datei muss umgewandelt werden.",
  "**Kein Ton in einem Webspiel**: Der Browser wartet, bis der Spieler den Bildschirm zum ersten Mal berührt.",
  "**Am Ende passiert nichts**: **{N:En boucle}** steht auf {N:Oui}.",
 ]),
 ('h2', "Weiter geht es", 'plus'),
 ('p', "Öffne unter **{N:Exemples}** „Video-Test“: Vier Knöpfe zeigen jeden Knoten. Lies auch [Der Novel-Modus](guide:novel), um zwischen zwei Videos eine Geschichte zu erzählen."),
]
