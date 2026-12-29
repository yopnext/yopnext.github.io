"""Guide « Parents, enfants et groupes » (YopNext), langue de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Eltern, Kinder und Gruppen"
MENU = "Eltern und Gruppen"
SOUS_TITRE = "Anleitung · mit Screenshots"
DESCRIPTION = "In YopNext kann ein Objekt ein Elternobjekt haben: Das Schwert folgt dem Helden, die Lebensleiste folgt dem Gegner. Gruppen räumen die Objektliste auf und lassen sich mit einem Tipp ausblenden oder sperren."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 294."
PIED = "YopNext · Eltern und Gruppen"
BLOCS = [

 ('h2', "Wofür das gut ist", 'but'),
 ('p', "Ein **Kind** folgt seinem **Elternobjekt**: Wenn das Elternobjekt sich bewegt, dreht, wächst oder umdreht, macht das Kind dasselbe. Das ist perfekt für ein Schwert in der Hand eines Helden, einen Hut, eine Lebensleiste über einem Gegner oder die Flammen eines Raumschiffs."),
 ('p', "Eine **Gruppe** bewegt nichts: Sie räumt die Objektliste auf, wie ein Ordner."),

 ('h2', "1. Einem Objekt ein Elternobjekt geben", 'parent'),
 ('p', "Es gibt zwei Wege, nimm den, der dir besser gefällt."),
 ('ul', [
  "**Über das Menü**: Tippe das Objekt an, öffne **{N:Réglages}**, dann den Teil **{N:Place}**. Ganz unten zeigt das Menü **{N:Parent}** die Objekte der Szene: Tippe das an, das das Elternobjekt sein soll.",
  "**Durch Ziehen**: Lass in **{N:Objets de la scène}** den Finger einen Moment auf einer Zeile liegen und zieh sie dann auf das Objekt, das ihr Elternobjekt sein soll. Ein kleines Schild sagt dir, was gleich passiert.",
 ]),
 ('img', 'parents_1.jpg', "„Sol 2“ wird auf „Plateforme“ gezogen: Das Schild kündigt es an. Rechts das Menü {N:Parent}"),
 ('tip', "Ein Fehler? Tippe auf **↶**: Alles ist wieder wie vorher."),

 ('h2', "2. Die Objektliste lesen", 'liste'),
 ('ul', [
  "Ein Kind steht unter seinem Elternobjekt, etwas nach rechts gerückt, mit einem kleinen Winkel **└**.",
  "Der Pfeil **▼** vor einem Elternobjekt klappt seine Kinder ein, um Platz zu sparen. Tippe noch einmal darauf, um sie wieder zu sehen.",
  "Ein Kind kann selbst auch Kinder haben.",
 ]),

 ('h2', "3. Ein Elternobjekt entfernen", 'enlever'),
 ('p', "Wähle im Menü **{N:Parent}** den Eintrag **{N:(aucun)}**. Oder zieh die Zeile des Kindes auf eine leere Stelle der Liste: Das Schild sagt **{N:libre}**."),
 ('img', 'parents_2.jpg', "Das Menü {N:Parent} ist aufgeklappt: {N:(aucun)} entfernt das Elternobjekt"),

 ('h2', "4. Was das Kind mitmacht", 'suit'),
 ('ul', [
  "**Die Position**: Es bewegt sich mit seinem Elternobjekt.",
  "**Die Drehung**: Es dreht sich um sein Elternobjekt.",
  "**Die Größe**: Es wächst und schrumpft mit ihm.",
  "**Das Spiegeln** (in 2D): Wenn der Held sich umdreht, um nach links zu gehen, wechselt sein Schwert auf die andere Seite.",
 ]),
 ('p', "Das klappt im Editor und während des Spiels. Das Kind bleibt frei: Deine Knoten können es immer noch bewegen, es wird einfach zusätzlich von seinem Elternobjekt mitgenommen."),
 ('tip', "**{N:Dupliquer}** bei einem Elternobjekt kopiert auch seine Kinder. Wenn du ein Elternobjekt löschst, werden seine Kinder nicht gelöscht: Sie rücken eine Stufe nach oben."),

 ('h2', "5. Mit Gruppen aufräumen", 'groupes'),
 ('ul', [
  "Tippe ein Objekt an, dann **{N:Nouveau groupe}**: Es kommt in eine neue Gruppe.",
  "Um ein weiteres Objekt hinzuzufügen, zieh seine Zeile auf den Titel der Gruppe oder wähle die Gruppe im Menü **{N:Groupe}** in **{N:Réglages}**.",
  "Tippe auf den Titel der Gruppe, um ihren Namen zu ändern, oder auf **{N:Défaire}**, um sie aufzulösen (die Objekte bleiben).",
  "Das Auge und das Schloss im Titel blenden alle Objekte der Gruppe auf einmal aus oder sperren sie.",
  "Der Pfeil **▼** klappt die Gruppe ein.",
 ]),

 ('h2', "Gut zu wissen", 'savoir'),
 ('ul', [
  "Ein Objekt kann nicht das Elternobjekt seines eigenen Elternobjekts sein: YopNext bietet das nicht an.",
  "Ein Kind hat kein Menü **{N:Groupe}**: Es ist bei seinem Elternobjekt eingeordnet.",
  "Das mitgemachte Spiegeln klappt in 2D, mit einem Bild oder einer Bilderfolge.",
  "Wenn sich das Kind auch mit Physik bewegt (es fällt, es rollt), ziehen beide an ihm: Nimm für ein Kind lieber **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Wie es weitergeht", 'plus'),
 ('p', "Alle Einstellungen des Fensters stehen in [Die Einstellungen eines Objekts](guide:objet). Für ein Objekt aus mehreren Teilen, das du wiederverwendest, schau dir [Ein Prefab erstellen](guide:prefab) an."),
]
