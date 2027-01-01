"""Page pour débutants « Créer un jeu Android sans programmer », langue : it (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Creare un gioco Android senza programmare: il tuo primo gioco, passo dopo passo"
MENU = "Crea il tuo primo gioco Android"
SOUS_TITRE = "Tutorial per principianti · non serve sapere nulla · gratis"
DESCRIPTION = "Crea un vero piccolo gioco Android senza scrivere codice, su tablet o telefono: un eroe che corre e salta, monete, un punteggio e poi il tuo APK."
DEPUIS = "Usiamo **YopNext**, un motore di giochi gratuito che si installa su Android (versione 8 o successiva) o su un PC Windows. [Scarica YopNext](accueil:essai)"
PIED = "YopNext · Crea il tuo primo gioco"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "Il gioco che creerai: un folletto corre, salta e prende 3 monete"),
 ("p", "Sì, si può creare un gioco Android **senza saper programmare** e perfino **senza computer**. In YopNext metti degli oggetti in una scena, poi colleghi delle piccole schede, i **nodi**, per dire che cosa succede: «quando il folletto tocca una moneta, la moneta sparisce»."),
 ("p", "Alla fine di questa pagina avrai un piccolo gioco completo, da installare sul telefono e da dare ai tuoi amici."),

 ("h2", "1. Creare il progetto", "projet"),
 ("ol", [
  "Installa YopNext con il [pulsante di download](accueil:essai), poi aprilo.",
  "Tocca **{N:+ Créer un projet...}** e scrivi il nome del tuo gioco.",
  "Lascia **2D** e **{N:Paysage (couché)}**, poi tocca **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Un nuovo progetto in 2D"),
 ("p", "Il **riquadro giallo** mostra ciò che vedrà il giocatore. Il tuo lavoro si salva da solo."),

 ("h2", "2. Mettere il terreno", "sol"),
 ("ol", [
  "Tocca **{N:+ Ajouter...}**, poi **{N:Formes de base}**, **{N:Carré}** e **{N:Ajouter}**.",
  "A destra, in **{N:Réglages}**, tocca la piccola **catena** accanto a **{N:Largeur, hauteur}** per spegnerla: larghezza e altezza si regolano così separatamente.",
  "Scrivi questi numeri: X = `0`, Y = `-4`, larghezza = `16`, altezza = `1`.",
  "Scendi un po' in **{N:Réglages}**, tocca **{N:Couleur}** e scegli un verde.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "Il terreno riempie la parte bassa del riquadro giallo"),
 ("tip", "Un quadrato è già impostato su **{N:Solide (ne bouge pas)}**: l'eroe potrà camminarci sopra. Le distanze sono in metri e il punto 0, 0 è al centro del riquadro."),

 ("h2", "3. Aggiungere l'eroe", "heros"),
 ("ol", [
  "Tocca **{N:+ Ajouter...}**, poi **{N:Formes de base}**, **{N:Image}** e **{N:Ajouter}**. Si apre una striscia in basso.",
  "Nel menu della striscia scegli **{N:Images fournies}**, tocca **{N:Lutin}**, poi chiudi la striscia con la croce.",
  "Posizionalo: X = `-5`, Y = `-2.9`.",
  "Scendi in **{N:Réglages}** fino a **{N:Comportement}**. Tocca **{N:Tombe (gravité)}** e scegli **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Una sola scelta, e il folletto sa correre e saltare"),
 ("p", "Tocca **{N:▶  Jouer}**, in alto a destra. I pulsanti **<**, **>** e **{N:Saut}** ci sono già: il tuo folletto corre e salta! Tocca **{N:Arrêter}** per tornare."),
 ("tip", "Hai dei disegni tuoi? Scegli **{N:Mes images}** nello stesso menu."),

 ("h2", "4. Aggiungere tre monete", "pieces"),
 ("ol", [
  "Aggiungi una **{N:Pièce}**, come hai fatto con il folletto.",
  "Nella casella **{N:Tag}**, in cima a **{N:Réglages}**, scrivi `coin`. Un tag è un'etichetta: dice al gioco che questo oggetto è una moneta.",
  "Metti la larghezza a `1`, poi posizionala: X = `-1`, Y = `-2`.",
  "Tocca **{N:Dupliquer}**: la copia ha già lo stesso tag. Posizionala: X = `2`, Y = `-1.5`. Per prenderla bisognerà saltare.",
  "Tocca ancora **{N:Dupliquer}**: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "Le tre monete hanno lo stesso tag: coin (la terza è nascosta dalla finestra, a destra)"),

 ("h2", "5. Mostrare il punteggio", "score"),
 ("p", "Il punteggio è un numero che il gioco deve ricordare. Lo mettiamo in una **variabile**: una scatola con un nome."),
 ("ol", [
  "A sinistra, tocca **{N:Variables...}**, poi **{N:+ Variable}**.",
  "Scrivi il nome `score`, non cambiare altro e tocca **{N:Valider}**. Chiudi la finestra.",
  "Tocca **{N:+ Ajouter...}**, poi **{N:Textes}**, **{N:Texte}** e **{N:Ajouter}**. Mettilo in alto: X = `0`, Y = `3.5`.",
  "Nella casella **{N:Le texte}**, scrivi `Punti: {score}`.",
 ]),
 ("tip", "Durante il gioco, `{score}` viene sostituito da solo con il numero. Non dimenticare le parentesi graffe { }."),

 ("h2", "6. Raccogliere le monete con 3 nodi", "noeuds"),
 ("p", "Qui altri scriverebbero del codice. Tu colleghi tre schede. Tocca **{N:Nœuds}**, in alto."),
 ("img", "premier_jeu/{langue}/5.jpg", "«Quando il folletto tocca una moneta, distruggere la moneta e aggiungere 1 al punteggio»"),
 ("ol", [
  "Tocca il grande **+**, poi **{N:Quand touche un tag}** in **{N:Événements}**. Sulla scheda scegli **{N:Lutin}**; tocca la casella **{N:Tag}**, poi **coin** nell'elenco, e chiudi con la croce.",
  "Metti il dito sulla piccola freccia a destra della scheda, tira il filo verso destra e lascialo in un punto vuoto. Si apre il menu: scegli **{N:Objets}**, poi **{N:Détruire}**. Le due schede sono già collegate!",
  "Su **{N:Détruire}**, scegli **{N:L'objet concerné}**: è la moneta appena toccata.",
  "Tira un filo da **{N:Détruire}**: **{N:Variables}**, poi **{N:Ajouter à variable}**. Aggiunge già 1 a **score**.",
 ]),
 ("p", "Tocca **{N:▶  Jouer}**: le monete spariscono e il punteggio sale."),

 ("h2", "7. Mostrare «Hai vinto!»", "gagne"),
 ("ol", [
  "Tira un filo da **{N:Ajouter à variable}**: **{N:Conditions}**, poi **{N:Si variable}**.",
  "Lascia **score** e **{N:est au moins}**, e sostituisci `0` con `3`.",
  "Tira un filo dall'uscita **{N:oui}**: **{N:Affichage et sons}**, poi **{N:Afficher}**. Scrivi `Hai vinto!` nella casella.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Se il punteggio è almeno 3, mostrare «Hai vinto!»"),

 ("h2", "8. Mettere un cielo azzurro", "ciel"),
 ("p", "Torna su **{N:Scène}**, poi tocca **{N:Réglages de la scène...}**, la scheda **{N:Ambiance}** e **{N:Changer}** accanto a **{N:Fond pendant le jeu}**. Scegli un azzurro."),
 ("img", "premier_jeu/{langue}/8.jpg", "Tre monete: hai vinto!"),

 ("h2", "9. Creare l'APK del tuo gioco", "apk"),
 ("p", "Un **APK** è il file che installa un gioco su Android. YopNext lo crea direttamente sul tuo tablet o telefono, senza computer."),
 ("ol", [
  "Tocca **{N:Projet}**, poi **{N:Publier le jeu (APK, page web)...}**",
  "Controlla il nome del gioco e tocca **{N:Exporter le jeu en APK (Android)}**. Scegli dove salvare il file.",
  "Apri il file per installare il gioco. Android chiede un permesso: è normale per un gioco che non viene dal Play Store.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "Un APK per Android, oppure una pagina web che si apre ovunque"),
 ("tip", "Lavori su PC? L'APK si crea da un dispositivo Android: [passa il progetto dall'uno all'altro](guide:pc#passer). Il PC può creare un gioco Windows (.exe) o una pagina web."),

 ("h2", "Domande frequenti", "questions"),
 ("ul", [
  "**È davvero gratis?** Sì, YopNext si scarica gratis e non contiene pubblicità.",
  "**Serve un computer?** No. Tutto questo tutorial si fa con il dito, su un tablet o un telefono.",
  "**Si può fare un gioco in 3D?** Sì, con gli stessi nodi: all'inizio scegli **3D** invece di 2D.",
  "**Come do il mio gioco a un amico?** Mandagli il file APK: per giocare non gli serve YopNext.",
  "**Si può pubblicare il gioco su Google Play?** Non direttamente: Google Play chiede un altro formato, AAB, che YopNext non crea ancora. Puoi condividere l'APK o la pagina web.",
 ]),

 ("h2", "E adesso?", "suite"),
 ("ul", [
  "Aggiungi un nemico, delle vite, un secondo livello o la musica: ogni idea ha la sua mini scheda in [Le basi con i nodi](guide:bases).",
  "Dipingi un vero scenario con il dito: [Dipingere uno scenario (2D)](guide:pinceau-2d).",
  "Regola la velocità e il salto del folletto: [Il comportamento di un oggetto](guide:comportement).",
  "Apri un gioco già fatto e guarda come funziona: scheda **{N:Exemples}**, nella [schermata iniziale](guide:accueil).",
 ]),
]
