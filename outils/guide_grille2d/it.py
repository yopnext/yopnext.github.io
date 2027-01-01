"""Guide « La grille aimantée (2D) » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "La griglia magnetica in 2D in YopNext"
MENU = "La griglia magnetica (2D)"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "Mostra una griglia sulla tua scena 2D in YopNext: piattaforme, trappole e scenari si attaccano alle caselle, bordo a bordo, senza buchi. Misura, colore e inizio regolabili."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 310."
PIED = "YopNext · La griglia magnetica (2D)"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "In una scena 2D, la griglia magnetica aiuta a mettere gli oggetti dritti e bordo a bordo: piattaforme, pavimenti, trappole, casse. Durante il gioco non si vede mai."),

 ('h2', "Accendere la griglia", 'allumer'),
 ('img', 'grille2d_1.jpg', "La griglia accesa, con la sua finestra: il pulsante della griglia è blu"),
 ('ol', [
  "Apri una scena 2D e tocca il pulsante della griglia, in alto, accanto a **{N:Déplacer}**. Diventa blu e la finestra si apre.",
  "Tocca un oggetto per sceglierlo. La finestra dice quante caselle occupa.",
  "Trascinalo: si attacca alla casella più vicina.",
 ]),
 ('tip', "Accendere la griglia non sposta nulla. La croce chiude la finestra, ma la griglia resta accesa: tocca il pulsante della griglia per rivedere la finestra, e ancora una volta per spegnerla."),

 ('h2', "Mettere, duplicare, ingrandire", 'poser'),
 ('ul', [
  "**Trascinare**: il posto dove andrà l'oggetto si vede in blu. In basso poggia sempre su una linea: una piccola cassa tocca davvero il pavimento.",
  "**{N:Dupliquer}**: la copia va subito accanto, nel primo posto libero.",
  "**Tirare una maniglia**: il bordo si ferma su una linea, quello di fronte non si muove.",
  "**Aggiungere un oggetto**: arriva già in una casella.",
 ]),
 ('img', 'grille2d_2.jpg', "Durante il gesto, la casella è blu"),
 ('img', 'grille2d_3.jpg', "Una piattaforma duplicata due volte: nessun buco"),

 ('h2', "Scegliere la misura delle caselle", 'taille'),
 ('ul', [
  "**−** e **+**, oppure scrivi un numero in **{N:Cases (px)}**. 100 pixel sono 1 metro: lo schermo del gioco è allora di 16 × 9 caselle.",
  "**{N:Comme l'objet}**: le caselle prendono la misura dell'oggetto scelto.",
  "**{N:Coller l'objet}**: mette l'oggetto scelto nella casella più vicina. Comodo per un livello già iniziato.",
  "**{N:Voir}** e **{N:Aimanter}** sono separati: puoi vedere la griglia senza che gli oggetti si attacchino.",
 ]),
 ('tip', "Per riempire un intero livello con il dito, leggi [Dipingere uno scenario (2D)](guide:pinceau-2d)."),

 ('h2', "Le altre impostazioni", 'reglages'),
 ('img', 'grille2d_4.jpg', "Tocca {N:Plus...} per vedere tutto"),
 ('ul', [
  "**{N:Cases carrées}**: spegnilo per scegliere larghezza e altezza separatamente.",
  "**{N:Couleur}**, **{N:Visibilité}** e **{N:Épaisseur}**: per vedere bene la griglia sul tuo scenario.",
  "**{N:Devant les objets}** o **{N:Derrière les objets}**: dove viene disegnata la griglia.",
  "**{N:Au centre}**: una casella al centro della scena, come quelle del nodo **{N:Placer sur la case}**. **{N:À l'objet}**: la griglia parte dall'oggetto scelto.",
  "**{N:Le dessin}**: il vuoto attorno a un'immagine non conta. **{N:Toute l'image}**: conta.",
 ]),

 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**L'oggetto esce dalla casella**: la sua misura non è un numero intero di caselle. Tira una maniglia o tocca **{N:Comme l'objet}**.",
  "**Resta un buco tra due immagini**: in **{N:Plus...}**, scegli **{N:Le dessin}**.",
  "**Solo un lato combacia quando ingrandisco**: l'oggetto mantiene le proporzioni. Spegni la catena accanto a **{N:Largeur, hauteur}**.",
  "**Le maniglie non si attaccano**: l'oggetto è ruotato di sbieco.",
 ]),
 ('p', "In 3D, la griglia ha anche i piani, un pennello e un rettangolo: leggi [Costruire con la griglia (3D)](guide:grille)."),
]
