"""Guide « terrain » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Creare un paesaggio 3D in YopNext"
MENU = "Terreno 3D"
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = "Montagne, fiumi, foreste: scolpire, dipingere e piantare un paesaggio 3D con il dito in YopNext, poi camminarci sopra nel gioco."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 304. Le schermate sono in francese."
PIED = "YopNext · Terreno 3D"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Con questo strumento crei il suolo del tuo gioco 3D con il dito: montagne, valli, sentieri, foreste, laghi. Puoi anche partire da un paesaggio già pronto e ritoccarlo."),
 ('h2', "Il tuo primo paesaggio in 1 minuto", 'ouvrir'),
 ('ol', [
  "Apri una scena 3D, poi **{N:Outils}** → **{N:Terrain 3D...}**.",
  "Nella scheda **{N:Relief}**, scegli un modello nell'elenco sotto **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** o **{N:Falaises}**.",
  "Tocca **{N:Créer}**. Il paesaggio arriva, già colorato.",
 ]),
 ('img', 'terrain_1.jpg', "La scheda {N:Relief}, con il modello {N:Montagnes}"),
 ('tip', "Un dito dipinge, due dita muovono la vista. Il pulsante **{N:Vue}** permette di girare con un dito solo, **{N:Dessus}** mostra tutto dall'alto. **↶** annulla l'ultimo tratto."),
 ('h2', "Scolpire il suolo", 'relief'),
 ('p', "Scegli uno strumento, poi fai scorrere il dito sul suolo. Più insisti, più agisce:"),
 ('ul', [
  "**{N:Monter}** e **{N:Creuser}**: una collina, una buca. I sei cerchi gialli cambiano la forma del pennello.",
  "**{N:Aplatir}**: un punto piatto, per mettere una casa o una strada.",
  "**{N:Lisser}**: addolcisce i pendii troppo ripidi.",
  "**{N:Bosses}**: un suolo irregolare, più naturale.",
  "**{N:Paliers}**: grandi gradini.",
  "**{N:Taille}** e **{N:Force}**: la larghezza del pennello e la sua potenza.",
 ]),
 ('p', "**{N:Plat}** azzera tutto, **{N:Tout lisser}** addolcisce tutto il paesaggio. **{N:Image → relief}** crea il rilievo da un'immagine grigia del tuo progetto: nero = in basso, bianco = in alto."),
 ('tip', "Gli oggetti posati sul suolo salgono e scendono con lui."),
 ('h2', "Dipingere il suolo", 'peinture'),
 ('img', 'terrain_2.jpg', "La scheda {N:Peinture}: un sentiero di terra dipinto con il dito"),
 ('p', "Hai quattro livelli. Tocca un livello, scegli la sua immagine qui sotto (erba, terra, roccia, sabbia, neve...), poi dipingi."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext dipinge da solo secondo l'altezza e la pendenza. Appena dipingi a mano, la casella si toglie.",
  "**{N:Remplir}**: mette il livello scelto dappertutto.",
  "**Le tue immagini**: importale in PNG negli Assets, cartella **{N:Images}**. Arrivano dopo quelle di YopNext, con la freccia ▶.",
 ]),
 ('h2', "Piantare alberi e rocce", 'plantes'),
 ('img', 'terrain_3.jpg', "La scheda {N:Plantes}: abeti, alberi e rocce mescolati"),
 ('ol', [
  "Tocca quello che vuoi piantare. Puoi sceglierne più di uno, YopNext li mescola.",
  "Tocca **{N:Planter}**, poi fai scorrere il dito sul suolo. **{N:Densité}** li avvicina di più o di meno, **{N:Grandeur}** cambia la loro grandezza.",
  "Per toglierne, tocca **{N:Arracher}** e ripassaci sopra.",
 ]),
 ('tip', "Ci sono anche i tuoi modelli 3D importati. Le piante sono 2 000 al massimo. Sono decorazioni: il giocatore le attraversa e un nodo non può sceglierle. Per un albero che blocca, metti un vero oggetto."),
 ('h2', "Aggiungere l'acqua", 'eau'),
 ('img', 'terrain_4.jpg', "La scheda {N:Eau}: un'isola, una laguna"),
 ('p', "Spunta **{N:Eau}**: riempie tutto ciò che sta sotto la sua altezza. Per un lago, scava una buca; per un fiume, un lungo solco."),
 ('ul', [
  "**{N:Hauteur}**: alza o abbassa il livello dell'acqua.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: colori già pronti. **{N:Autre...}**: il colore che vuoi.",
  "**{N:Opacité}** e **{N:Vagues}**: vedere il fondo o no, e il movimento dell'acqua.",
 ]),
 ('h2', "Nel gioco", 'jeu'),
 ('img', 'terrain_6.jpg', "Il paesaggio nel gioco"),
 ('p', "Chiudi lo strumento con la croce, poi tocca **{N:▶  Jouer}**: il terreno è già solido, non c'è niente da regolare."),
 ('ul', [
  "Un **{N:Personnage (joystick, saut)}** cammina sui pendii, un oggetto **{N:Tombe (gravité)}** rotola fino in fondo.",
  "Anche una semplice decorazione posata sul suolo segue il rilievo quando un nodo la sposta.",
  "L'acqua non blocca e non fa annegare. Per reagire quando il giocatore ci entra, mettici dentro un {N:Cube} in **{N:Décor (traversable)}**, opacità 0, e usa il nodo **{N:Quand se touchent}**.",
 ]),
 ('h2', "Conservare e riutilizzare un paesaggio", 'maps'),
 ('img', 'terrain_5.jpg', "La scheda {N:Réglages}: nome della mappa, grandezza del terreno e viste"),
 ('p', "In **{N:Réglages}**, scrivi un nome e tocca **{N:Enregistrer}**: il tuo paesaggio va negli Assets, cartella **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}**: mette una mappa salvata nella scena aperta. È una copia: cambiare la scena non cambia la mappa.",
  "**{N:Taille du terrain}**: 100, 200 o 300 m di lato. Più è grande, meno il rilievo è dettagliato.",
  "**{N:Partager}**, negli Assets: manda la tua mappa a qualcuno, che la apre con **{N:Importer...}**.",
 ]),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Lo strumento non si apre**: gli serve una scena 3D.",
  "**Il gioco va a scatti**: metti meno piante e togli la spunta a **{N:Ombres des plantes}** in **{N:Réglages}**.",
  "**Un oggetto è sepolto o galleggia**: sceglilo e cambia la sua posizione **Y** (l'altezza).",
  "**Il mio dito muove la vista invece di dipingere**: il pulsante **{N:Vue}** è acceso, toccalo.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "Leggi anche [Costruire con la griglia](guide:grille), [Telecamera di una scena 3D](guide:camera-3d) e [Fare un'auto](guide:voiture): va benissimo sulle colline."),
]
