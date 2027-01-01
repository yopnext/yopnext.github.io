TITRE = 'Salire su un veicolo e scendere in YopNext'
MENU = 'Salire su un veicolo (3D)'
SOUS_TITRE = 'Guida · con schermate'
DESCRIPTION = "Il tuo personaggio cammina, sale su un'auto o su una moto volante, guida e poi scende in YopNext: la casella da spuntare, il conducente visibile, i pulsanti e i nodi."
DEPUIS = 'ℹ️ Per YopNext, a partire dalla versione 319. Le schermate sono in francese.'
PIED = 'YopNext · Salire su un veicolo (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Senza nessun nodo', 'simple'),
 ('ol', [
  'In una scena 3D, tocca **{N:+ Ajouter...}** e aggiungi **{N:Chevalier animé}**, poi **{N:Voiture}** o **{N:Moto volante}**.',
  'Scegli il veicolo. In **{N:Réglages}**, parte **{N:Comportement}**, tocca **{N:Réglages...}**.',
  'Spunta **{N:On peut monter dedans}**.',
  'Tocca **{N:▶  Jouer}**. Avvicina il personaggio al veicolo: appare il pulsante **{N:Monter (véhicule)|Monter}**. Al volante diventa **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Accanto al camion: appare il pulsante {N:Monter (véhicule)|Monter}'),
 ('p', "I pulsanti e la camera passano da soli dal personaggio al veicolo. Finché non c'è nessuno dentro, aspetta parcheggiato, a motore spento. Su PC: il tasto E."),

 ('h2', 'Vedere il conducente', 'conducteur'),
 ('p', "L'impostazione **{N:Conducteur}** propone **{N:Caché}** (il personaggio sparisce nel veicolo) o **{N:Visible}** (lo si vede seduto sopra, per una moto o un kart)."),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. Il cavaliere è seduto sulla moto'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: alza o abbassa il personaggio sul sedile.',
  '**{N:Siège avant (m)}**: lo sposta in avanti, o indietro con un numero negativo.',
 ]),
 ('tip', "Il personaggio si siede se il suo modello 3D ha un'animazione il cui nome comincia con `Sit`. Il cavaliere incluso ne ha una. Altrimenti resta in piedi."),

 ('h2', 'Il tuo pulsante', 'bouton'),
 ('p', "Nella tua scena HUD, aggiungi un **{N:Bouton d'action}** e scegli **{N:Monter / descendre (véhicule)|Monter / descendre}** in **{N:Ce bouton fait}**. Sostituisce il pulsante incluso."),
 ('p', 'Gli altri tuoi pulsanti si vedono solo quando servono: i pedali al volante, il salto a piedi.'),

 ('h2', 'Con i nodi', 'noeuds'),
 ('p', 'Il nodo **{N:Quand on monte / descend (3D)}** avvia quello che vuoi in quel momento: un messaggio, un rumore, una musica.'),
 ('img', 'monter/{langue}/monte.png', "Un messaggio quando il personaggio sale sull'auto"),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: scegli il veicolo, poi **{N:On monte}** o **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: fa salire o scendere un personaggio. **{N:L'un ou l'autre}**: scende se è dentro, altrimenti sale.",
  '**{N:Si est dans un véhicule (3D)}**: due uscite, sì e no. Esempio: la guardia non attacca un giocatore in auto.',
 ]),
 ('p', "Con **{N:Monter (de loin)}**, il personaggio sale anche dall'altro capo della scena. Esempio: toccare l'auto per salire."),
 ('img', 'monter/{langue}/toucher.png', "Basta toccare l'auto per salire"),

 ('h2', 'Se non funziona', 'souci'),
 ('ul', [
  '**Nessun pulsante**: avvicinati di più e controlla che la casella sia spuntata.',
  '**Ancora nessun pulsante**: il personaggio deve essere su **{N:Personnage (joystick, saut)}**, e i suoi **{N:Commandes}** non su **{N:Aucune}**.',
  "**L'auto parte senza di me**: la casella **{N:On peut monter dedans}** non è spuntata.",
  '**La moto parcheggiata tiene il suo pilota**: viene da una versione più vecchia. Elimina il suo file in **{N:Assets}**, poi aggiungila di nuovo.',
  '**Niente di tutto questo in 2D**: i veicoli esistono solo in una scena 3D.',
 ]),

 ('h2', 'Per andare oltre', 'plus'),
 ('p', "In **{N:Exemples}**, apri «Salire su un veicolo»: un cavaliere, un camion e una moto volante. Leggi anche [Creare un'auto](guide:voiture) e [Creare una moto volante](guide:vaisseau)."),
]
