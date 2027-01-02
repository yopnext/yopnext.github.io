TITRE = 'Eine Druckwelle in YopNext'
MENU = 'Eine Druckwelle'
SOUS_TITRE = 'Anleitung · mit Screenshots'
DESCRIPTION = 'In YopNext löst ein einziger Knoten eine Druckwelle aus, die das Bild verbiegt, in 2D und in 3D: Explosion, Raumschiff-Antrieb, sehr harter Schlag. Mit dem Beispiel eines Schiffs und seines schwarzen Rauchs.'
DEPUIS = 'ℹ️ Für YopNext, ab Version 321.'
PIED = 'YopNext · Eine Druckwelle'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Ein Ring geht von einem Objekt aus, wächst und verbiegt das Bild hinter sich, als würde sich die Luft verdrehen. Ideal für eine Explosion, einen Schiffsantrieb oder einen sehr harten Schlag. Ein Knoten genügt, derselbe in 2D und in 3D.'),
 ('img', 'onde_1.jpg', 'Die Welle verbiegt den Himmel rund um das Schiff'),

 ('h2', 'Eine Welle auslösen', 'noeud'),
 ('ol', [
  'Füge bei den Knoten ein Ereignis hinzu, zum Beispiel **{N:Au clic sur un objet}**.',
  'Verbinde es mit **{N:Onde de choc}** (unter **{N:Particules et effets}**) und wähle das Objekt, von dem sie ausgeht.',
  'Tippe auf **{N:▶  Jouer}** und dann auf das Objekt: Die Welle startet.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Ein Tipp auf das Schiff löst eine starke Welle aus'),
 ('tip', 'Du musst nichts in die Szene setzen: Die Welle startet in der Mitte des Objekts. Sie bleibt dort, wo sie entstanden ist, auch wenn das Objekt weiterfliegt.'),

 ('h2', 'Die Einstellungen', 'reglages'),
 ('ul', [
  '**Die Stärke**: {N:Légère}, {N:Normale}, {N:Forte} oder {N:Énorme}.',
  '**{N:Taille (m)}**: wie weit sich der Ring um das Objekt ausbreitet.',
  '**{N:Secondes}**: wie lange das dauert. Kurz ist ein harter Schlag, lang eine langsame Welle.',
  '**{N:Bords simples}** oder **{N:Bords colorés}**: Mit Farben schimmert der Rand ein wenig wie ein Regenbogen.',
 ]),

 ('h2', 'Ein Schiff und sein schwarzer Rauch', 'vaisseau'),
 ('p', 'Der Rauch steckt nicht in diesem Knoten: Er ist ein Effekt aus dem Werkzeug [Partikel](guide:particules), der am Schiff hängt.'),
 ('ol', [
  'Tippe auf **{N:Outils}**, dann auf **{N:Particules...}**, und wähle die Vorlage **{N:Fumée}**.',
  'Nimm auf der Seite **{N:Apparence}** fast schwarze Farben und erhöhe die **{N:Opacité}**.',
  'Stelle auf der Seite **{N:Mouvement}** **{N:Direction}** zum Heck des Schiffs. In 3D schiebst du stattdessen **{N:Avant / arrière}** ganz nach hinten.',
  'Tippe auf **{N:Enregistrer}**, dann auf **{N:Poser dans la scène}**, und setze den Rauch ans Heck des Schiffs.',
  'Tippe auf den Rauch und wähle in seinen Einstellungen das Schiff bei **{N:Parent}**: Er folgt ihm überallhin ([mehr dazu](guide:parents)).',
  'Für regelmäßige Wellen verbinde **{N:Toutes les}** mit **{N:Onde de choc}**, mit dem Schiff.',
 ]),
 ('img', 'onde_2.jpg', 'Derselbe Effekt in 3D: Die Säulen verbiegen sich, wenn die Welle vorbeizieht'),

 ('h2', 'Wenn es nicht klappt', 'souci'),
 ('ul', [
  '**Man sieht fast nichts**: Die Welle verbiegt, was hinter ihr liegt. Auf einem einfarbigen Hintergrund gibt es nichts zu verbiegen. Füge eine Kulisse hinzu: Sterne, Bäume, Wände.',
  '**Keine Welle in 3D**: Sie ist aus, wenn **{N:Qualité 3D}** auf **{N:Basse}** steht oder wenn **{N:Automatique}** die Qualität gesenkt hat, weil das Gerät Mühe hatte. Diese Einstellung findest du in den [Szenen-Einstellungen](guide:scene).',
  '**Meine Tasten verbiegen sich auch**: In 2D verbiegt die Welle das ganze Bild, auch die Tasten. In 3D bewegen sich die HUD-Tasten nicht.',
  '**Eine Welle verschwindet plötzlich**: Es gibt höchstens 6 gleichzeitig. Die älteste macht Platz.',
 ]),

 ('h2', 'Wie es weitergeht', 'plus'),
 ('p', 'Öffne unter **{N:Exemples}** „Das dunkle Schiff“: Es zeigt die Welle und den Rauch, erst in 2D, dann in 3D.'),
]
