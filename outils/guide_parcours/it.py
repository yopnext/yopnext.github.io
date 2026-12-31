"""Guide « Parcours » (YopNext), langue it. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Disegnare il percorso dei nemici'
MENU = 'Creare un percorso'
SOUS_TITRE = 'Guida · con immagini'
DESCRIPTION = "In YopNext disegna con il dito il percorso che seguono i nemici, un'auto o una guardia: curve, incroci, pause. Il nodo «Segui il percorso» fa il resto."
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Per YopNext, dalla versione 309.'
PIED = 'YopNext · Creare un percorso'
BLOCS = [
 ('h2', 'A cosa serve', 'but'),
 ('p', 'Mostri che avanzano verso il tuo castello, una guardia che fa la ronda, un treno sui binari: disegni un **percorso** con il dito nella scena e i tuoi oggetti lo seguono da soli. Durante il gioco è invisibile.'),
 ('h2', '1. Disegnare il percorso', 'dessiner'),
 ('ol', ['In una scena 2D tocca **{N:+ Ajouter...}**, poi **{N:Créer un parcours}**.', "C'è già un percorso di 3 punti. Tocca la scena: continua fino al tuo dito.", 'Trascina un punto per spostarlo, o un piccolo **+** per aggiungerne uno in mezzo.']),
 ('img', 'parcours_1.jpg', "Il percorso arriva con 3 punti: verde la partenza, rosso l'arrivo"),
 ('h2', '2. Fare un incrocio', 'carrefour'),
 ('ol', ['Tocca un punto del percorso: accanto appare una **freccia blu**.', 'Tira questa freccia nel vuoto: crea una seconda uscita. Tirala fino a un altro punto: si collega.', "Il punto diventa un rombo e la finestra chiede come scegliere l'uscita."]),
 ('ul', ['**{N:Au hasard}**: regola la probabilità di ogni uscita con − e +.', "**{N:Chacun son tour}**: il primo prende l'uscita 1, il successivo l'uscita 2, e così via.", "**{N:Selon une variable}**: la variabile vale 1, è l'uscita 1; vale 2, è l'uscita 2. Comodo per uno scambio ferroviario."]),
 ('img', 'parcours_2.jpg', 'Un incrocio con due uscite: il rombo è il punto scelto'),
 ('h2', '3. Regolare il percorso', 'regler'),
 ('ul', ["**{N:Attendre ici}**: l'oggetto si ferma qualche secondo su questo punto.", '**{N:Départ ici}**: il percorso comincia da questo punto.', '**{N:Enlever le point}**: i suoi vicini si uniscono.', '**{N:Virages arrondis}**: gira dolcemente invece che di colpo.', '**{N:Voir passer}**: dei cerchietti seguono il percorso, senza avviare il gioco.', '**{N:Fini}** mette via il percorso. Per tornarci: toccalo, poi **{N:Modifier le parcours...}** nella finestra **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, con curve arrotondate'),
 ('h2', '4. Farlo seguire', 'suivre'),
 ('ol', ["Nei nodi aggiungi **{N:Suivre le parcours}** dopo l'evento che vuoi.", "Scegli l'oggetto, poi il percorso: il primo della scena è già scelto.", "Avvia il gioco: l'oggetto si mette alla partenza e parte."]),
 ('ul', ['Alla fine: **{N:Une fois}** si ferma, **{N:En boucle}** ricomincia, **{N:Aller-retour}** torna indietro.', 'In tanti: **{N:En file}**, **{N:Chacun sa voie}** fianco a fianco, o **{N:Ils se dépassent}** quando uno è più veloce.', "La sua immagine: **{N:Image retournée}** quando va a sinistra, o **{N:Image qui tourne}** per un'auto vista dall'alto."]),
 ('img', 'parcours_4.jpg', "Il nodo: l'oggetto, il percorso, cosa fa alla fine, la velocità"),
 ('h2', '5. Quando arriva', 'arrivee'),
 ('p', "Il nodo **{N:Quand arrive au bout du chemin}** scatta a ogni arrivo: togli una vita, poi distruggi il nemico, per esempio. Per un'ondata di mostri crea delle copie con **{N:Faire apparaître}** e fai seguire il percorso a ogni copia."),
 ('h2', "6. Usarlo in un'altra scena", 'autre-scene'),
 ('p', '**{N:Fini}** mette il percorso anche tra i file del progetto: **{N:Assets...}**, cartella **{N:Parcours}**. Lì puoi rinominarlo, duplicarlo o eliminarlo.'),
 ('ul', ["Apri l'altra scena, poi **{N:Assets...}**, cartella **{N:Parcours}**: sceglilo e tocca **{N:Placer}**.", 'È una **copia**: cambiarla non cambia il percorso della prima scena.', '**{N:Modifier}** riapre il disegno, se quel percorso è nella scena aperta.']),
 ('img', 'parcours_5.jpg', 'La cartella dei percorsi, con un piccolo disegno di ognuno'),
 ('h2', 'Buono a sapersi', 'savoir'),
 ('ul', ['Un percorso che torna alla partenza gira senza fine: non ha un arrivo.', '**{N:Course (en boucle)}** funziona su un percorso ad anello, senza incroci.', 'Il percorso è un oggetto della lista: puoi spostarlo, ingrandirlo o duplicarlo.', 'Solo nelle scene 2D. In 3D usa **{N:Étapes par tag}**: gli oggetti con lo stesso tag fanno da tappe.']),
 ('h2', 'Per saperne di più', 'plus'),
 ('p', 'Per fermare i tuoi personaggi: [la zona a più punti](guide:zone-points). Altri modi di muoversi: [il comportamento](guide:comportement).'),
]
