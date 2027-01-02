"""Guide « Peindre un décor (2D) » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Dipingere uno scenario in 2D in YopNext: pennello, rettangolo e gomma"
MENU = "Dipingere uno scenario (2D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Dipingi con il dito lo scenario del tuo gioco 2D in YopNext: pennello, rettangolo e gomma, casella per casella. Ogni immagine può essere un semplice sfondo, un suolo solido o un oggetto da raccogliere."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 328."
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
 ('att', "**Attenzione: ciò che dipingi come {N:Objet} NON va nel livello.** È tutto spiegato in [I livelli](guide:pinceau-2d#calques)."),
 ('p', "Con la barra aperta, ciò che è solido ha un contorno arancione e gli oggetti uno viola. Questi colori non si vedono mai durante il gioco. Ogni immagine conserva la sua scelta."),
 ('tip', "**Questa scelta vale per le prossime immagini che dipingi.** Se passi il mattone da **{N:Décor}** a **{N:Solide}**, i mattoni già dipinti non cambiano: saranno solidi quelli nuovi. Per quelli vecchi, leggi [Cambiare ciò che è già dipinto](guide:pinceau-2d#changer)."),

 ('h2', "Cambiare ciò che è già dipinto", 'changer'),
 ('img', 'pinceau2d_3.jpg', "Il primo mattone è diventato sfondo, gli altri due restano solidi"),
 ('ol', [
  "Tocca l'immagine nella barra, poi **{N:Décor}**, **{N:Solide}** o **{N:Objet}**. Nella scena non cambia ancora niente.",
  "Passa il dito sui pezzi da cambiare: cambiano solo quelli.",
  "Oppure tocca **{N:Tout changer (%1)}**: cambiano tutti i pezzi di quell'immagine. Il numero dice quanti.",
 ]),
 ('tip', "Guarda il contorno arancione: se sparisce, l'eroe ora può attraversare il pezzo."),

 ('h2', "Dipingere con un foglio di immagini", 'planche'),
 ('p', "Un foglio è una grande immagine piena di piccoli disegni: suoli, alberi, case. YopNext lo ritaglia da solo."),
 ('img', 'pinceau2d_4.jpg', "L'albero è preso intero dal foglio, poi dipinto sui mattoni"),
 ('ol', [
  "Tocca la casella **{N:Planche}** della barra, poi scegli la tua immagine. Puoi anche importarne una.",
  "Il foglio si apre accanto alla scena, o sopra la barra se tieni lo schermo in verticale. Tocca un disegno: è preso intero, anche se occupa più riquadri.",
  "Dipingi subito nella scena. Il foglio resta aperto finché non tocchi la sua croce.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Una zona di tre riquadri presa con un solo gesto, poi dipinta con un solo tocco"),
 ('ul', [
  "**Trascina sul foglio**: viene presa tutta la zona, come una sola grande immagine.",
  "**{N:Carreau}**: se il ritaglio non va bene, cambia la dimensione con − e +. **{N:Écart}** serve quando c'è uno spazio vuoto tra i disegni.",
  "**{N:Garder dans le bandeau}**: il disegno scelto va nella barra, per ritrovarlo a foglio chiuso. **{N:Enlever du bandeau}** lo toglie.",
 ]),
 ('tip', "Un riquadro pieno, come la terra, all'inizio è **{N:Solide}**; un albero o un fiore è **{N:Décor}**. Puoi scegliere altro prima di dipingere."),

 ('h2', "I livelli: davanti o dietro", 'calques'),
 ('p', "Un livello è come un foglio trasparente: dipingi lo sfondo su uno, il suolo su un altro. Il pennello, il rettangolo e la gomma agiscono solo nel livello scelto, senza rovinare gli altri."),
 ('att', "**CIÒ CHE DIPINGI COME {N:Objet} NON VA NEL LIVELLO.** Alcune immagini, come la palla o la margherita, partono da sole come **{N:Objet}**. Per dipingere nel livello, tocca prima **{N:Décor}** o **{N:Solide}**."),
 ('img', 'pinceau2d_7.jpg', "Dipinta come oggetto, la margherita resta a parte: non è nel livello «Sol» (suolo), e il messaggio lo dice"),
 ('img', 'pinceau2d_6.jpg', "La finestra dei livelli: ciò che è in alto nella lista sta davanti, e il nome dell'eroe mostra il suo posto"),
 ('ol', [
  "Nella barra, tocca il pulsante arancione **{N:Calque : %1}**: si apre la lista.",
  "Tocca il nome di un livello per dipingerci. Il suo nome appare nella barra.",
  "Per aggiungerne uno, tocca **+** accanto al pulsante arancione, o **+ {N:Calque}** in fondo alla lista.",
 ]),
 ('ul', [
  "**L'occhio**: nasconde il livello mentre dipingi. Nel gioco si vede comunque.",
  "**Il lucchetto**: protegge il livello, il pennello e la gomma non lo toccano più.",
  "**▲ e ▼**: spostano il livello davanti o dietro, anche rispetto all'eroe.",
  "**La matita**: cambia il suo nome.",
  "**Il cestino**: elimina il livello e tutto ciò che vi è dipinto. ↶ lo riporta.",
 ]),
 ('tip', "La finestra **{N:Calques}** si sposta dal titolo e si ingrandisce dai bordi. **−** la riduce, e la volta dopo ritrova il suo posto."),
 ('tip', "Dipingere su un'immagine dello stesso livello la sostituisce. Per mettere un fiore davanti a un muro senza cancellarlo, dipingilo in un altro livello."),
 ('tip', "Per spostare un intero livello, chiudi la barra, tocca il suo nome nella lista degli oggetti della scena, poi trascinalo."),

 ('h2', "Spostare la barra", 'bandeau'),
 ('ul', [
  "**Le quattro frecce, a sinistra**: trascinale per spostare la barra. Un semplice tocco la manda in alto o in basso sullo schermo.",
  "**La freccia in diagonale, a destra**: tirala per ingrandire la barra e vedere più immagini. Funziona anche un semplice tocco.",
  "**Il triangolo**: si ripiega, per vedere meglio la scena.",
  "**La croce**: si chiude. Per continuare più tardi, tocca il tuo **{N:Décor peint}** nella scena, poi **{N:Peindre...}** nelle sue impostazioni.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il mio disegno non è nel livello**: è dipinto come **{N:Objet}**. Scegli **{N:Décor}** o **{N:Solide}**, poi dipingi di nuovo.",
  "**Non si dipinge niente**: il livello scelto è nascosto o protetto. Apri la lista, poi tocca il suo occhio o il suo lucchetto.",
  "**L'eroe attraversa il suolo**: non ha il contorno arancione. Scegli la sua immagine, tocca **{N:Solide}**, poi **{N:Tout changer (%1)}**.",
  "**L'eroe sbatte contro un albero**: è il contrario, scegli **{N:Décor}** per quell'albero.",
  "**Il dito sposta la vista invece di dipingere**: nessuno strumento è acceso. Tocca **{N:Pinceau}**.",
  "**Non riesco a raccogliere una moneta**: è dipinta come sfondo. Scegli **{N:Objet}**, poi usa il nodo **{N:Quand se touchent}**.",
 ]),
 ('p', "In 3D, la griglia ha il suo pennello: leggi [Costruire con la griglia (3D)](guide:grille)."),
]
