"""Guide « Le pantin physique » (YopNext), langue de. Mise en forme : voir outils/generer_site.py."""
TITRE = "Die Physik-Puppe"
MENU = "Physik-Puppe"
SOUS_TITRE = "Anleitung · mit Bildern"
DESCRIPTION = "Bilder in YopNext miteinander verbinden und so einen Buggy, einen Kran, eine Brücke oder eine Stoffpuppe bauen: Räder, Federn, Seile, Motoren, Ausprobieren mit dem Finger und Knoten."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Für YopNext, ab Version 302."
PIED = "YopNext · Physik-Puppe"
BLOCS = [
 ('h2', "Wozu das gut ist", 'but'),
 ('p', "Eine Physik-Puppe besteht aus mehreren verbundenen Bildern. Sie fallen, rollen und pendeln wirklich. Du kannst einen Buggy, einen Kran, eine Brücke oder eine Stoffpuppe bauen... Das ist für 2D-Szenen."),
 ('img', 'pantin_1.jpg', "Das Puppen-Werkzeug: links die Teile, unten die Verbindungen, rechts die Einstellungen"),
 ('tip', "Für eine Figur, die du selbst animierst (gehen, winken), wähle lieber **{N:Animé}**."),
 ('h2', "1. Teile hinzufügen", 'pieces'),
 ('ol', [
  "Tippe auf **{N:Outils}**, dann auf **{N:Pantin...}** Wähle oben links **{N:Physique}**.",
  "Tippe auf **{N:Ajouter des morceaux}** und wähle deine Bilder, oder hole welche von deinem Gerät mit **{N:Importer...}** Du brauchst ein Bild pro Teil: Fahrgestell, Rad, Kopf...",
  "Ziehe die Teile zusammen. Zwei Teile, die sich berühren, müssen sich ein wenig überlappen.",
 ]),
 ('tip', "Du hast nur ein einziges Bild? **{N:Découper un personnage}** schneidet es in Stücke."),
 ('h2', "2. Teile verbinden", 'liaisons'),
 ('p', "Öffne den Reiter **{N:Physique}**. Tippe unten auf eine Verbindung, dann auf die Stelle, wo sich zwei Teile überlappen. Bei Feder, Seil und Seilrolle ziehst du den Finger von einem Teil zum anderen."),
 ('img', 'pantin/{langue}/liaisons.jpg', "Das Beispiel „Alle Verbindungen“: eine Verbindung pro Feld"),
 ('table', ["Verbindung", "Was sie macht", "Gut für"], [
  ["{N:Charnière}", "Das Teil dreht sich um einen Punkt.", "Einen Arm, eine Tür"],
  ["{N:Soudure}", "Die beiden Teile kleben zusammen. Mit **{N:Souple}** wackeln sie ein wenig.", "Einen Kopf auf dem Hals"],
  ["{N:Ressort}", "Sie dehnt sich, zieht sich zusammen und kommt zurück.", "Einen Stoßdämpfer"],
  ["{N:Corde}", "Es hält das Teil fest, ohne es zu schieben.", "Eine Abrissbirne, eine Laterne"],
  ["{N:Roue}", "Das Teil rollt, mit Federung und Motor.", "Ein Auto"],
  ["{N:Glissière}", "Das Teil gleitet an einer Linie entlang.", "Einen Aufzug, einen Kolben"],
  ["{N:Poulie}", "Wenn ein Teil steigt, sinkt das andere.", "Ein Gegengewicht"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** verbindet überlappende Teile von allein. Ein rundes Teil wird zum Rad."),
 ('h2', "3. Einstellen", 'regler'),
 ('p', "Tippe auf den Kreis einer Verbindung oder auf ein Teil: Rechts erscheinen die Einstellungen."),
 ('ul', [
  "**{N:Moteur}**: Das Rad oder das Gelenk dreht sich von allein. Ein Gelenk kann auch einen Winkel ansteuern, wie der Arm eines Krans.",
  "**{N:Raideur}** und **{N:Amortissement (%)}**: Je steifer, desto weniger gibt es nach; je mehr Dämpfung, desto schneller hört es auf zu federn.",
  "**{N:Peut casser}**: Die Verbindung löst sich, wenn der Stoß zu stark ist.",
  "**{N:Fixe}**: Das Teil bewegt sich nicht mehr, die anderen bewegen sich darum herum.",
  "**{N:Poids}**, **{N:Rebond (%)}** und **{N:Frottement}** stellst du für jedes Teil ein. Mit mehr Reibung greift ein Rad besser auf der Straße.",
  "**{N:Se prend au doigt}**: Diese Einstellung siehst du, wenn nichts ausgewählt ist. Bei **{N:Oui}** kann der Spieler die Teile im Spiel greifen, auch mehrere gleichzeitig.",
 ]),
 ('img', 'pantin_2.jpg', "Der Motor des Vorderrads: Geschwindigkeit und Kraft"),
 ('h2', "4. Ausprobieren, dann platzieren", 'essayer'),
 ('ol', [
  "Tippe auf **{N:Essayer}**. Greife ein Teil mit dem Finger und ziehe. **{N:Ralenti}** zeigt genau, was passiert, **{N:Secouer}** prüft, ob alles hält.",
  "Tippe auf **{N:Arrêter}**, verbessere bei Bedarf etwas und tippe dann auf **{N:Enregistrer}**.",
  "Tippe auf **{N:Poser dans la scène}**. Du brauchst auch einen Boden: ein Objekt mit dem Verhalten **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Beim Ausprobieren fährt der Buggy über einen holprigen Boden"),
 ('h2', "5. Mit Knoten steuern", 'noeuds'),
 ('p', "Vier Knoten sind dafür gemacht. Du findest sie in der Familie **{N:Physique}**, unter **{N:Pantin physique}**. Schreibe bei **{N:Pièce (vide : toutes)}** den Namen eines Teils, oder lass es leer für alle."),
 ('img', 'pantin/{langue}/rouler.png', "Der Buggy fährt, solange die rechte Taste gedrückt ist"),
 ('ul', [
  "**{N:Moteur du pantin}**: die Geschwindigkeit in Umdrehungen pro Sekunde. Eine negative Zahl fährt rückwärts, 0 schaltet den Motor aus. Steuert das Gelenk einen Winkel an, schreibe diesen Winkel.",
  "**{N:Casser une liaison (pantin)}**: Das Teil löst sich.",
  "**{N:Changer une pièce (pantin)}**: ein Teil zeigen, verstecken, vergrößern oder schwerer machen.",
  "**{N:Régler une liaison (pantin)}**: Steifigkeit, Dämpfung oder Motorkraft ändern.",
 ]),
 ('tip', "Im Werkzeug muss der Motor auf **{N:Oui}** stehen, sonst macht **{N:Moteur du pantin}** nichts. Stelle seine Geschwindigkeit auf 0, damit der Buggy auf den Spieler wartet."),
 ('h2', "Wenn es nicht klappt", 'souci'),
 ('ul', [
  "**Die Verbindung lässt sich nicht setzen**: Tippe auf eine Stelle, wo sich zwei Teile überlappen.",
  "**Ein Teil fällt einfach ab**: Keine Verbindung hält es.",
  "**Alles fällt ins Leere**: Der Boden ist nicht **{N:Solide (ne bouge pas)}**.",
  "**Das Auto fährt nicht**: Erhöhe **{N:Force du moteur}** oder die Reibung der Räder.",
  "**Es fehlen Teile**: Eine Physik-Puppe hat höchstens 24.",
 ]),
 ('h2', "Mehr dazu", 'plus'),
 ('p', "Öffne in **{N:Exemples}** „Alle Verbindungen“, um alles mit dem Finger zu greifen, und „Die Buggy-Werkstatt“ für ein komplettes Spiel. Um zwei normale Objekte zu verbinden, gibt es auch den Knoten **{N:Relier}**."),
]
