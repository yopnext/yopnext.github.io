TITRE = 'Gegner, die in YopNext um Wände herumgehen'
MENU = 'Gegner, die um Wände herumgehen (2D)'
SOUS_TITRE = 'Anleitung · mit Screenshots'
DESCRIPTION = 'In YopNext findet ein Gegner seinen Weg zum Helden von selbst: Er geht um Wände herum und durch offene Türen. Mit einem einzigen Knoten, oder ganz ohne Knoten mit einer Patrouille.'
DEPUIS = 'ℹ️ Für YopNext, ab Version 320. Die Screenshots sind auf Französisch.'
PIED = 'YopNext · Gegner, die um Wände herumgehen (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'In einem Verlies oder Labyrinth von oben findet der Gegner seinen Weg selbst. Du musst keine Felder oder Punkte setzen: Er schaut sich deine Wände an.'),
 ('img', 'contourner_1.jpg', 'Rot ist um die Wände herum zum blauen Helden gegangen. Grau geht geradeaus und bleibt hängen'),

 ('h2', 'Mit einem Knoten', 'noeud'),
 ('ol', [
  'Füge deinen Helden ein und stelle ihn auf **{N:Personnage vu de dessus}**. Stelle deine Wände auf **{N:Solide (ne bouge pas)}**.',
  'Füge den Gegner ein und stelle ihn auch auf **{N:Personnage vu de dessus}**, mit **{N:Commandes}** auf **{N:Aucune}**.',
  'Verbinde bei den Knoten **{N:Au démarrage}** mit **{N:Poursuivre}**: zuerst der Gegner, dann der Held.',
  'Tippe auf **{N:▶  Jouer}** und versteck dich hinter einer Wand: Er geht außen herum.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Zwei Knoten genügen'),
 ('ul', [
  '**{N:Contourne les murs}** oder **{N:Va tout droit}**: Ein neuer Knoten geht herum. In deinen älteren Projekten ändert sich nichts: Er geht geradeaus, bis du das andere wählst.',
  "**{N:Sans passage : s'approche}**: Ist alles zu, geht er so nah wie möglich an den Helden heran.",
  '**{N:Sans passage : attend}**: Ist alles zu, bleibt er stehen. Er läuft weiter, sobald ein Weg aufgeht.',
 ]),

 ('h2', 'Eine Wache auf ihrer Runde, ohne Knoten', 'patrouille'),
 ('ol', [
  'Stelle die Wache auf **{N:Patrouille}** und tippe auf **{N:Réglages...}**.',
  'Stelle **{N:Départ vers}** auf **{N:Haut}** oder **{N:Bas}**: Dann kann sie in alle Richtungen gehen.',
  'Schreibe eine Entfernung in **{N:Poursuit le héros (m)}**, zum Beispiel `5`.',
  "Zwei Einstellungen erscheinen: **{N:Devant un mur}** (wähle **{N:Contourne}**) und **{N:Sans passage}** ({N:S'approche} oder {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'Die Patrouille und ihre zwei Einstellungen: {N:Devant un mur} und {N:Sans passage}'),
 ('p', 'Ist der Held zu weit weg, geht die Wache um die Wände herum zurück an ihren Platz und dreht wieder ihre Runde.'),

 ('h2', 'Was als Wand zählt', 'murs'),
 ('ul', [
  'Objekte auf **{N:Solide (ne bouge pas)}**, feste Kulisse, die du mit dem Pinsel gemalt hast, und [Zonen mit mehreren Punkten](guide:zone-points), die blockieren.',
  'Keine Wand: **{N:Décor (traversable)}** und ein Objekt, bei dem **{N:Capteur (détecte, sans choc)}** angehakt ist.',
  'Eine Kiste auf **{N:Tombe (gravité)}** ist auch keine Wand: Der Gegner schiebt sie weg.',
  'Der Gegner beachtet seine eigene Größe: Ein großes Monster passt nicht durch eine kleine Lücke.',
 ]),
 ('tip', 'Geht im Spiel eine Tür auf oder zu, ändert sich sein Weg: Er sucht von selbst einen neuen.'),

 ('h2', 'Wenn es nicht klappt', 'souci'),
 ('ul', [
  '**Er bleibt an der Wand hängen**: Sieh nach, ob der Knoten auf **{N:Contourne les murs}** steht.',
  '**Er bewegt sich nicht**: Vielleicht ist der Weg zu eng für ihn. Mach den Gegner kleiner oder den Gang breiter.',
  '**Er geht durch Wände**: Deine Wände stehen auf **{N:Décor (traversable)}**. Stelle sie auf **{N:Solide (ne bouge pas)}**.',
  '**Ich sehe {N:Devant un mur} nicht**: Du brauchst **{N:Départ vers}** auf **{N:Haut}** oder **{N:Bas}** und eine Entfernung in **{N:Poursuit le héros (m)}**.',
  '**Mein Spiel ist von der Seite oder in 3D**: Dort geht der Gegner immer geradeaus.',
  '**Meine Gegner laufen ineinander**: Sie gehen um Wände herum, weichen sich aber nicht gegenseitig aus.',
 ]),

 ('h2', 'Wie es weitergeht', 'plus'),
 ('p', 'Öffne in **{N:Exemples}** „Die Wachen im Verlies“ und schließe die Tür: Sie suchen einen anderen Weg. Lies auch [Verhalten](guide:comportement#patrouille) und [Eine Kulisse malen](guide:pinceau-2d).'),
]
