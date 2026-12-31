"""Guide « Zone à plusieurs points » (YopNext), langue it. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Disegnare una zona a più punti'
MENU = 'Zona a più punti'
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = 'In YopNext disegna con il dito un muro invisibile, la riva di un lago o il bordo del tuo livello: vietato entrare, vietato uscire o semplice rilevamento. E un pulsante mostra tutto ciò che blocca nella scena.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 307."
PIED = 'YopNext · Zona a più punti'
BLOCS = [
 ('h2', 'A cosa serve', 'but'),
 ('p', 'Un muro invisibile, la riva di un lago, una scogliera, il bordo di tutto il livello: la **zona a più punti** si disegna con il dito, direttamente nella scena, con la forma che vuoi. È invisibile durante il gioco.'),
 ('h2', '1. Disegnare la zona', 'dessiner'),
 ('ol', ['In una scena 2D tocca **{N:+ Ajouter...}**, poi **{N:Zone à plusieurs points}**.', 'Al centro dello schermo appare un rettangolo a 4 punti: trascina i suoi punti per dargli la tua forma.', 'Preferisci partire da zero? Tocca **{N:Tout effacer}**, poi la scena: ogni tocco mette un punto, e toccare il primo punto chiude il contorno.']),
 ('img', 'zone_points_0.jpg', 'La zona arriva come rettangolo: resta da spostare i suoi punti'),
 ('tip', 'Con due dita sposti la vista senza mettere punti.'),
 ('h2', '2. Scegliere cosa fa', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (rosso): nessuno può entrarci. Per un muro, una roccia, un lago.", "**{N:Interdit de sortir}** (blu): ciò che è dentro non può più uscire. Per il bordo di un livello o di un'arena.", '**{N:Ne bloque pas}** (verde): la si attraversa, ma sa quando viene toccata.']),
 ('img', 'zone_points_3.jpg', "{N:Interdit de sortir}: l'ombra è dal lato dove non si può andare"),
 ('h2', '3. Cambiare la forma', 'changer'),
 ('ul', ['Trascina un punto per spostarlo.', 'Trascina un piccolo **+** per aggiungere un punto lì.', 'Tocca un punto (diventa bianco), poi **{N:Enlever le point}**.', 'Un errore? Le frecce **↶** e **↷**, in alto sullo schermo.', '**{N:Fini}** mette via la zona. Per tornarci: toccala, poi **{N:Modifier les points...}** nella finestra **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', 'I piccoli + aggiungono un punto; il punto bianco è quello appena toccato'),
 ('att', 'Se il contorno si incrocia, YopNext ti avvisa in arancione: finché si incrocia, la zona non blocca nulla.'),
 ('h2', '4. Reagire quando viene toccata', 'noeuds'),
 ('p', "Il nodo **{N:Quand se touchent}** funziona con tutti e tre i tipi: scegli il tuo eroe e la zona. Con **{N:Interdit de sortir}**, scatta quando l'eroe arriva contro il bordo."),
 ('h2', '5. Vedere cosa blocca', 'voir'),
 ('p', 'Il tuo eroe si ferma senza motivo? Nella barra in alto tocca il pulsante con il piccolo muro di mattoni: tutto ciò che ferma i personaggi viene contornato di rosso, anche ciò che è invisibile o trasparente. Toccalo di nuovo per spegnerlo.'),
 ('img', 'zone_points_4.jpg', 'In rosso: tutto ciò che è solido nella scena'),
 ('h2', 'Buono a sapersi', 'savoir'),
 ('ul', ['La zona è un oggetto della lista: puoi spostarla, ingrandirla, ruotarla, duplicarla.', "Per sceglierla con il dito, tocca il suo disegno: l'interno, o il bordo per **{N:Interdit de sortir}**.", 'Solo nelle scene 2D.']),
 ('h2', 'Per saperne di più', 'plus'),
 ('p', 'Per la forma di una sola immagine, regola piuttosto la sua [zona di contatto](guide:zone). I modi di muoversi: [il comportamento](guide:comportement).'),
]
