TITRE = 'Creare una gara 3D con avversari in YopNext'
MENU = 'Creare una gara (3D)'
SOUS_TITRE = 'Guida · con schermate'
DESCRIPTION = 'Un circuito, avversari che guidano da soli, la posizione, i giri e il traguardo: una gara 3D completa in YopNext, con pochi nodi.'
DEPUIS = 'ℹ️ Per YopNext, a partire dalla versione 318. Le schermate sono in francese.'
PIED = 'YopNext · Creare una gara (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "Ti serve un veicolo da guidare: [un'auto](guide:voiture) o [una moto volante](guide:vaisseau). Questa guida aggiunge la gara."),
 ('img', 'course_1.jpg', 'La posizione, il giro, la minimappa e il tachimetro di «Moto del deserto»'),

 ('h2', '1. Il circuito', 'circuit'),
 ('ol', [
  'Metti piccoli oggetti, per esempio **{N:Plaque}**, al centro della pista: uno ogni 15 metri circa, e uno in più nelle curve.',
  'Dai a tutti lo stesso tag, per esempio `track`.',
  'Togli la spunta a **{N:Visible}**: il giocatore non li vedrà, ma il circuito funziona lo stesso.',
 ]),
 ('att', "Mettili **nell'ordine della gara**: conta l'ordine della lista **{N:Objets de la scène}**. Il primo è la linea di partenza, e ne servono almeno 3."),

 ('h2', '2. Gli avversari', 'adversaires'),
 ('p', "Aggiungi un'altra auto o un'altra moto, poi questi due nodi:"),
 ('img', 'course/{langue}/rivale.png', 'Il rivale fa il giro del circuito, ancora e ancora'),
 ('ul', [
  '**Guida davvero**: frena prima delle curve, segue i dossi e torna in pista se resta bloccato.',
  '**{N:Vitesse}** è in metri al secondo: 22 = circa 80 km/h. Troppo forte per il giocatore? Abbassa questo numero.',
  "Più avversari: un nodo **{N:Suivre le parcours}** per ciascuno, con una velocità un po' diversa.",
 ]),

 ('h2', '3. La posizione e il giro', 'place'),
 ('p', 'Il nodo verde **{N:Course (3D)}** sa tutto della gara. Qui la variabile `position` segue la posizione del giocatore. Mostrala con un testo: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'La posizione del giocatore, 5 volte al secondo'),
 ('ul', [
  '**{N:Sa place}**: 1 = è primo.',
  '**{N:Son tour}**: il giro in corso, 1 alla partenza.',
  '**{N:Ses tours finis}**: 0 alla partenza.',
  '**{N:Combien de concurrents}**: anche il giocatore è contato.',
  '**{N:Distance à la piste (m)}**: per sapere se è uscito.',
 ]),
 ('tip', 'Tagliare non serve a niente: bisogna passare da tutte le tappe. Nella tua scena HUD, aggiungi anche **{N:Mini-carte}** e **{N:Compteur de vitesse}**.'),

 ('h2', '4. Il traguardo', 'arrivee'),
 ('p', "L'evento **{N:Quand un tour est fini}** parte a ogni passaggio sulla linea. Dopo 3 giri, la gara è finita:"),
 ('img', 'course/{langue}/arrivee.png', 'Dopo 3 giri: un messaggio, e la moto si ferma'),
 ('p', 'Per sapere se ha vinto, guarda **{N:Sa place}** in quel momento.'),

 ('h2', '5. Il giocatore esce dalla pista', 'piste'),
 ('p', 'Ogni secondo controlliamo se è lontano. Oltre i 20 metri, lo rimettiamo sul circuito:'),
 ('img', 'course/{langue}/piste.png', 'Perso nel deserto? Di nuovo in pista'),

 ('h2', 'Se non funziona', 'souci'),
 ('ul', [
  '**La posizione resta a 0**: serve almeno un avversario con **{N:Suivre le parcours}**, impostato su **{N:Course (en boucle)}** o **{N:Course avec dépassements (en boucle)}**.',
  '**Gli avversari vanno dove vogliono**: le tappe non sono in ordine. Guarda la lista **{N:Objets de la scène}**.',
  '**Un avversario taglia una curva**: aggiungi una tappa a metà della curva.',
 ]),

 ('h2', 'Per andare oltre', 'plus'),
 ('p', 'In **{N:Exemples}**, apri «Moto del deserto»: 3 giri contro 3 rivali, un conto alla rovescia, dei turbo e pulsanti propri. Tutto è fatto con i nodi. Leggi anche [Telecamera di una scena 3D](guide:camera-3d) e [Motore, polvere e segni](guide:objet#moteur).'),
]
