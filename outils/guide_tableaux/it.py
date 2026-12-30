"""Guide « tableaux » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Le tabelle di dati in YopNext"
MENU = "Tabelle di dati"
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = "Mettere in una tabella i mostri, le armi o i prezzi di un negozio, poi usarli nel gioco con i nodi di YopNext."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 304. Le schermate sono in francese."
PIED = "YopNext · Tabelle di dati"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Una tabella tiene le informazioni in ordine: una riga per mostro, una colonna per caratteristica (vita, attacco...). Cambi un numero in un solo posto e tutto il gioco si adegua. Molto pratico per nemici, armi, un negozio o un quiz."),
 ('img', 'tableaux_1.jpg', "L'esempio «Mostri» di YopNext: 5 mostri, 7 colonne"),
 ('h2', "Creare una tabella", 'creer'),
 ('ol', [
  "Tocca **{N:Outils}** → **{N:Tableaux de données...}**, poi **{N:+ Nouveau tableau}**. Per esercitarti, tocca invece **{N:Créer l'exemple « Monstres »}**.",
  "Tocca il **+** in alto a destra per aggiungere una colonna. Dalle un nome e un tipo: **{N:Texte}**, **{N:Nombre}** o **{N:Oui / Non}**.",
  "Tocca **{N:+ Ajouter une ligne}**, in basso, per ogni mostro o oggetto.",
  "Tocca una casella per scriverci, poi **{N:Terminé}** quando tutto è compilato.",
 ]),
 ('img', 'tableaux_2.jpg', "Toccando il nome di una colonna: si cambiano nome e tipo, o la si elimina"),
 ('tip', "Tocca il nome di una riga per copiarla, spostarla su o giù, o eliminarla."),
 ('h2', "Dare i valori a un mostro", 'remplir'),
 ('p', "Il modo più semplice: un nodo riempie tutte le variabili dell'oggetto in una volta."),
 ('ol', [
  "Scegli il tuo mostro e dagli delle variabili d'oggetto con **gli stessi nomi delle colonne**: «life», «attack». È tutto spiegato in [Le variabili](guide:variables).",
  "Metti il nodo **{N:Remplir depuis le tableau}**: scegli il mostro, la tabella, e scrivi il nome della riga.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "Il mostro prende la vita e l'attacco dell'Orc: 30 e 6"),
 ('tip', "Maiuscole e accenti non contano: la colonna «Life» riempie la variabile «life»."),
 ('h2', "Un mostro a caso", 'hasard'),
 ('p', "Al posto del nome, la riga accetta un numero: 1 è la prima. Tocca il rombo verde di **{N:Ligne}** e collega **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Con 3 righe nella tabella: un numero da 1 a 3"),
 ('h2', "Leggere una sola casella", 'lire'),
 ('p', "Il nodo verde **{N:Case du tableau}** dà una casella: scrivi la riga e la colonna. Si collega a qualsiasi casella di un altro nodo."),
 ('img', 'tableaux/{langue}/lire.png', "La variabile «price» prende il prezzo della spada: 50"),
 ('h2', "Mostrare tutta la tabella: un negozio", 'liste'),
 ('p', "Il nodo **{N:Pour chaque ligne}** rifà la stessa cosa per ogni riga. Ti servono la tabella «Shop» (Name, price) e un oggetto {N:Texte} chiamato «row», messo fuori dallo schermo: è il modello."),
 ('img', 'tableaux_3.jpg', "Il risultato nel gioco: una riga di testo per articolo"),
 ('img', 'tableaux/{langue}/boutique.png', "La ricetta completa"),
 ('ol', [
  "**{N:Pour chaque ligne}**: l'uscita in alto riparte una volta per articolo.",
  "**{N:Créer une copie à}**: una copia del testo. **{N:Numéro en cours}** × -1 la mette 1 metro più in basso ogni volta.",
  "**{N:Modifier le texte}** di **{N:L'objet concerné}** (la copia): **{N:Élément en cours}** dà il nome della riga, «Sword».",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** aggiunge il suo prezzo.",
 ]),
 ('tip', "Aggiungi un articolo alla tabella: appare nel negozio, senza toccare i nodi."),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il mostro tiene i vecchi valori**: la variabile non ha lo stesso nome della colonna, o è una variabile del gioco. Serve una variabile **dell'oggetto**.",
  "**Non succede niente, o è vuoto**: il nome della riga non è scritto come nella tabella. Attenzione agli spazi.",
  "**Tutte le righe sono nello stesso punto**: collega il calcolo a **Y**, non a X.",
  "**Voglio cambiare una casella durante il gioco**: una tabella non cambia durante la partita. Copia il valore in una variabile e cambia la variabile.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri «Il bestiario»: cinque mostri escono da una tabella, con colore, grandezza e verso. Leggi anche [Le variabili](guide:variables)."),
]
