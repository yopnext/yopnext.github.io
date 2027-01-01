TITRE = 'Nemici che aggirano i muri in YopNext'
MENU = 'Nemici che aggirano i muri (2D)'
SOUS_TITRE = 'Guida · con schermate'
DESCRIPTION = "In YopNext un nemico trova da solo la strada verso l'eroe: aggira i muri e passa dalle porte aperte. Con un solo nodo, o senza nodi con una pattuglia."
DEPUIS = 'ℹ️ Per YopNext, a partire dalla versione 320. Le schermate sono in francese.'
PIED = 'YopNext · Nemici che aggirano i muri (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "In un sotterraneo o in un labirinto visto dall'alto, il nemico cerca da solo la sua strada. Non ci sono caselle né punti da mettere: guarda i tuoi muri."),
 ('img', 'contourner_1.jpg', "Il rosso ha aggirato i muri per raggiungere l'eroe blu. Il grigio va dritto: resta attaccato"),

 ('h2', 'Con un nodo', 'noeud'),
 ('ol', [
  'Metti il tuo eroe e impostalo su **{N:Personnage vu de dessus}**. Imposta i muri su **{N:Solide (ne bouge pas)}**.',
  'Metti il nemico e imposta anche lui su **{N:Personnage vu de dessus}**, con **{N:Commandes}** su **{N:Aucune}**.',
  "Nei nodi, collega **{N:Au démarrage}** a **{N:Poursuivre}**: prima il nemico, poi l'eroe.",
  'Tocca **{N:▶  Jouer}** e nasconditi dietro un muro: lui ci gira intorno.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Bastano due nodi'),
 ('ul', [
  "**{N:Contourne les murs}** o **{N:Va tout droit}**: un nodo nuovo aggira i muri. Nei tuoi vecchi progetti non cambia niente: va dritto finché non scegli l'altro.",
  "**{N:Sans passage : s'approche}**: se è tutto chiuso, va il più vicino possibile all'eroe.",
  '**{N:Sans passage : attend}**: se è tutto chiuso, si ferma. Riparte appena si apre un passaggio.',
 ]),

 ('h2', 'Una guardia che fa la ronda, senza nodi', 'patrouille'),
 ('ol', [
  'Imposta la guardia su **{N:Patrouille}**, poi tocca **{N:Réglages...}**.',
  'Metti **{N:Départ vers}** su **{N:Haut}** o **{N:Bas}**: così può andare in tutte le direzioni.',
  'Scrivi una distanza in **{N:Poursuit le héros (m)}**, per esempio `5`.',
  "Compaiono due impostazioni: **{N:Devant un mur}** (scegli **{N:Contourne}**) e **{N:Sans passage}** ({N:S'approche} o {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'La pattuglia e le sue due impostazioni: {N:Devant un mur} e {N:Sans passage}'),
 ('p', "Quando l'eroe è troppo lontano, la guardia torna al suo posto aggirando i muri e riprende la ronda."),

 ('h2', 'Che cosa conta come muro', 'murs'),
 ('ul', [
  'Gli oggetti impostati su **{N:Solide (ne bouge pas)}**, lo scenario solido dipinto col pennello e le [zone a più punti](guide:zone-points) che bloccano.',
  'Non è un muro: il **{N:Décor (traversable)}**, né un oggetto con **{N:Capteur (détecte, sans choc)}** spuntato.',
  'Nemmeno una cassa impostata su **{N:Tombe (gravité)}** è un muro: il nemico la spinge.',
  'Il nemico tiene conto della sua grandezza: un mostro grosso non passa da un buco piccolo.',
 ]),
 ('tip', "Una porta che si apre o si chiude durante il gioco cambia la sua strada: ne cerca un'altra da solo."),

 ('h2', 'Se non funziona', 'souci'),
 ('ul', [
  '**Resta attaccato al muro**: controlla che il nodo sia su **{N:Contourne les murs}**.',
  '**Non si muove**: forse il passaggio è troppo stretto per lui. Rimpicciolisci il nemico o allarga il corridoio.',
  '**Attraversa i muri**: i tuoi muri sono su **{N:Décor (traversable)}**. Impostali su **{N:Solide (ne bouge pas)}**.',
  '**Non vedo {N:Devant un mur}**: servono **{N:Départ vers}** su **{N:Haut}** o **{N:Bas}** e una distanza in **{N:Poursuit le héros (m)}**.',
  '**Il mio gioco è visto di lato, o in 3D**: lì il nemico va sempre dritto.',
  '**I miei nemici si sovrappongono**: aggirano i muri, ma non si evitano tra loro.',
 ]),

 ('h2', 'Per andare oltre', 'plus'),
 ('p', 'In **{N:Exemples}**, apri «Le guardie del sotterraneo» e chiudi la porta per vederle cambiare strada. Leggi anche [Comportamento](guide:comportement#patrouille) e [Dipingere uno scenario](guide:pinceau-2d).'),
]
