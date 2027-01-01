"""Guide « Peindre un décor (2D) » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Dipingere uno scenario in 2D in YopNext: pennello, rettangolo e gomma"
MENU = "Dipingere uno scenario (2D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Dipingi con il dito lo scenario del tuo gioco 2D in YopNext: pennello, rettangolo e gomma, casella per casella. Ogni immagine può essere un semplice sfondo, un suolo solido o un oggetto da raccogliere."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 314."
PIED = "YopNext · Dipingere uno scenario (2D)"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Invece di mettere le immagini una per una, le dipingi con il dito: un suolo, un muro o una fila di monete con un solo gesto. E scegli che cosa l'eroe può attraversare oppure no."),

 ('h2', "Aprire il pennello", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "La barra in basso: gli strumenti, poi le tue immagini"),
 ('ol', [
  "In una scena 2D, tocca **{N:+ Ajouter...}**, poi **{N:Outils}**, **{N:Pinceau de décor}** e **{N:Ajouter}**.",
  "La griglia si accende e si apre una barra nella parte bassa dello schermo.",
  "Tocca un'immagine. Per aggiungerne una nuova, tocca la prima casella della barra.",
 ]),
 ('tip', "Un'altra strada: la finestra della griglia ha un pulsante **{N:Peindre avec cette grille...}**. Per scegliere la misura delle caselle, leggi [La griglia magnetica (2D)](guide:grille-2d)."),

 ('h2', "Dipingere, riempire, cancellare", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "Il muro di pietra si disegna durante il gesto, con la sua misura in caselle"),
 ('ul', [
  "**{N:Pinceau}**: tocca una casella, oppure trascina il dito per riempirne diverse.",
  "**{N:Rectangle}**: trascina da un angolo all'altro e tutto l'interno si riempie.",
  "**{N:Gomme}**: trascina su ciò che è dipinto per toglierlo. Quello che hai messo in altro modo non corre rischi.",
  "**−** e **+**: un'immagine grande, come un albero, può occupare più caselle.",
 ]),
 ('tip', "Trascina con due dita per spostare la vista, e tocca ↶ per annullare l'ultimo gesto."),

 ('h2', "Sfondo, solido o oggetto?", 'choix'),
 ('p', "Prima di dipingere, scegli che cosa farà l'immagine:"),
 ('ul', [
  "**{N:Décor}**: l'eroe ci passa davanti, niente lo blocca. Per un albero, un cespuglio, un fiore.",
  "**{N:Solide}**: l'eroe ci cammina sopra e ci sbatte contro. Per un suolo o un muro.",
  "**{N:Objet}**: ogni casella diventa un vero oggetto, per una moneta da raccogliere o un nemico. Regola bene il primo (il suo tag, il suo comportamento): i successivi sono sue copie.",
 ]),
 ('p', "Con la barra aperta, ciò che è solido ha un contorno arancione e gli oggetti uno viola. Questi colori non si vedono mai durante il gioco. Ogni immagine conserva la sua scelta."),

 ('h2', "Cambiare ciò che è già dipinto", 'changer'),
 ('img', 'pinceau2d_3.jpg', "Il primo mattone è diventato sfondo, gli altri due restano solidi"),
 ('ol', [
  "Tocca l'immagine nella barra, poi **{N:Décor}**, **{N:Solide}** o **{N:Objet}**. Nella scena non cambia ancora niente.",
  "Passa il dito sui pezzi da cambiare: cambiano solo quelli.",
  "Oppure tocca **{N:Tout changer (%1)}**: cambiano tutti i pezzi di quell'immagine. Il numero dice quanti.",
 ]),
 ('tip', "Guarda il contorno arancione: se sparisce, l'eroe ora può attraversare il pezzo."),

 ('h2', "Spostare la barra", 'bandeau'),
 ('ul', [
  "**Le due frecce**: la barra passa in alto o in basso sullo schermo.",
  "**Il triangolo**: si ripiega, per vedere meglio la scena.",
  "**La croce**: si chiude. Per continuare più tardi, tocca il tuo **{N:Décor peint}** nella scena, poi **{N:Peindre...}** nelle sue impostazioni.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**L'eroe attraversa il suolo**: non ha il contorno arancione. Scegli la sua immagine, tocca **{N:Solide}**, poi **{N:Tout changer (%1)}**.",
  "**L'eroe sbatte contro un albero**: è il contrario, scegli **{N:Décor}** per quell'albero.",
  "**Il dito sposta la vista invece di dipingere**: nessuno strumento è acceso. Tocca **{N:Pinceau}**.",
  "**Non riesco a raccogliere una moneta**: è dipinta come sfondo. Scegli **{N:Objet}**, poi usa il nodo **{N:Quand se touchent}**.",
 ]),
 ('p', "In 3D, la griglia ha il suo pennello: leggi [Costruire con la griglia (3D)](guide:grille)."),
]
