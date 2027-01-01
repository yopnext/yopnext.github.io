TITRE = 'Creare una moto volante da guidare in YopNext'
MENU = 'Creare una moto volante (3D)'
SOUS_TITRE = 'Guida · con schermate'
DESCRIPTION = 'Una moto volante o una navetta 3D che fluttua sopra il suolo, segue i pendii e si inclina nelle curve in YopNext: comandi, impostazioni, turbo e nodi.'
DEPUIS = 'ℹ️ Per YopNext, a partire dalla versione 318. Le schermate sono in francese.'
PIED = 'YopNext · Creare una moto volante (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'La moto già pronta', 'prete'),
 ('ol', [
  'In una scena 3D, tocca **{N:+ Ajouter...}**, poi **{N:Moto volante}**.',
  'Tocca **{N:▶  Jouer}**. Fluttua **senza nessun nodo**, e la telecamera la segue.',
 ]),
 ('img', 'vaisseau_1.jpg', 'Il gioco «Moto del deserto», da aprire in {N:Exemples}'),

 ('h2', 'Guidare', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: va avanti. **{N:Freiner}**: rallenta, ma non va mai indietro.',
  '**{N:Reculer}**: un pulsante a parte, per liberarsi.',
  '**<** e **>**: gira e si inclina. Se il dito scivola fuori dal pulsante, continua a girare finché non lo alzi.',
  'Su PC: le frecce della tastiera.',
 ]),
 ('p', 'Segue i pendii da sola e non si ribalta mai. Una parete troppo ripida la ferma.'),

 ('h2', 'Le impostazioni', 'reglages'),
 ('p', 'Scegli la moto. In **{N:Réglages}**, parte **{N:Comportement}**, tocca **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'Il modo di muoversi {N:Vaisseau} e le sue impostazioni'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: la distanza tra il suolo e la moto.',
  '**{N:Penche (°)}**: quanto si piega nelle curve. 0 = resta piatta.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** e **{N:Freins}**: più il numero è grande, più va veloce, parte forte o si ferma presto.',
  '**{N:Adhérence (%)}**: più il numero è piccolo, più scivola di lato nelle curve.',
 ]),
 ('tip', "I **{N:Commandes}** sono gli stessi dell'auto: pulsanti, joystick o inclinare il dispositivo. Leggi [Creare un'auto](guide:voiture#reglages)."),

 ('h2', 'Con il tuo modello 3D', 'modele'),
 ('p', "Importa il tuo modello e mettilo nella scena. In **{N:Réglages}**, parte **{N:Comportement}**, scegli **{N:Vaisseau}**. Funziona per una moto, un'astronave, un tappeto volante..."),

 ('h2', 'Il turbo', 'turbo'),
 ('p', 'Metti un oggetto sulla pista, per esempio una freccia, e dagli il tag `turbo`. Poi aggiungi questi due nodi:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'La moto tocca una freccia: 45 km/h in più per 1,3 secondi'),
 ('p', "Il nodo **{N:Turbo (véhicule 3D)}** funziona anche con un'auto. Frenare interrompe l'effetto."),

 ('h2', 'Comandare la moto con i nodi', 'commander'),
 ('p', 'Il nodo **{N:Commander le véhicule (3D)}** guida al posto del giocatore. Esempio: la moto aspetta 3 secondi prima di partire.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Una partenza da fermo, come in una vera gara'),
 ('ul', [
  "**{N:L'arrêter}**: frena e non risponde più. **{N:Laisser conduire}**: il giocatore riprende il controllo.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: per una scena da film o un tuo pilota.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: solo lo sterzo.',
  '**{N:Remettre sur la piste}**: torna al centro del circuito, ferma, nel verso giusto.',
 ]),
 ('att', 'Un ordine dura fino a **{N:Laisser conduire}**. Se il giocatore non può più guidare, manca questo nodo.'),
 ('p', 'Il tuo personaggio può anche salire sulla moto e scendere (versione 319): leggi [Salire su un veicolo](guide:monter).'),

 ('h2', 'Se non funziona', 'souci'),
 ('ul', [
  '**{N:Vaisseau} non è nella lista**: esiste solo in una scena 3D.',
  '**Va indietro quando accelero**: il davanti del tuo modello è dalla parte sbagliata. Giralo in un programma 3D, o usane un altro.',
  '**Attraversa un muro**: imposta il muro su **{N:Solide (ne bouge pas)}**.',
  "**Il turbo non fa niente**: il tag dell'oggetto e quello del nodo devono essere scritti allo stesso modo.",
 ]),

 ('h2', 'Per andare oltre', 'plus'),
 ('p', 'Aggiungi degli avversari: [Creare una gara](guide:course). Disegna i tuoi pulsanti e attaccali ai bordi dello schermo: [Pulsanti e interfaccia](guide:interface#hud). Disegna il deserto: [Terreno 3D](guide:terrain).'),
]
