"""Guide « Parents, enfants et groupes » (YopNext), langue it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Genitori, figli e gruppi"
MENU = "Genitori e gruppi"
SOUS_TITRE = "Guida · con schermate"
DESCRIPTION = "In YopNext, un oggetto può avere un genitore: la spada segue l'eroe, la barra della vita segue il nemico. I gruppi mettono in ordine la lista degli oggetti e si nascondono o si bloccano con un solo tocco."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, a partire dalla versione 294."
PIED = "YopNext · Genitori e gruppi"
BLOCS = [

 ('h2', "A cosa serve", 'but'),
 ('p', "Un **figlio** segue il suo **genitore**: quando il genitore si muove, gira, cresce o si volta, il figlio fa lo stesso. È perfetto per una spada in mano a un eroe, un cappello, una barra della vita sopra un nemico o le fiamme di un'astronave."),
 ('p', "Un **gruppo**, invece, non muove niente: serve a mettere in ordine la lista degli oggetti, come una cartella."),

 ('h2', "1. Dare un genitore a un oggetto", 'parent'),
 ('p', "Ci sono due modi, scegli quello che preferisci."),
 ('ul', [
  "**Con il menu**: tocca l'oggetto, apri **{N:Réglages}**, poi la parte **{N:Place}**. In fondo, il menu **{N:Parent}** mostra gli oggetti della scena: tocca quello che deve essere il genitore.",
  "**Trascinando**: in **{N:Objets de la scène}**, tieni il dito fermo un attimo su una riga, poi trascinala sull'oggetto che deve essere il suo genitore. Una piccola etichetta ti dice che cosa sta per succedere.",
 ]),
 ('img', 'parents_1.jpg', "Si trascina «Sol 2» su «Plateforme»: l'etichetta lo annuncia. A destra, il menu {N:Parent}"),
 ('tip', "Un errore? Tocca **↶**: tutto torna come prima."),

 ('h2', "2. Leggere la lista degli oggetti", 'liste'),
 ('ul', [
  "Un figlio è scritto sotto il suo genitore, spostato a destra, con un piccolo angolo **└**.",
  "La freccia **▼** davanti a un genitore ripiega i suoi figli, per guadagnare spazio. Toccala di nuovo per rivederli.",
  "Un figlio può avere a sua volta dei figli.",
 ]),

 ('h2', "3. Togliere un genitore", 'enlever'),
 ('p', "Nel menu **{N:Parent}**, scegli **{N:(aucun)}**. Oppure trascina la riga del figlio su un punto vuoto della lista: l'etichetta dice **{N:libre}**."),
 ('img', 'parents_2.jpg', "Il menu {N:Parent} aperto: {N:(aucun)} toglie il genitore"),

 ('h2', "4. Che cosa segue il figlio", 'suit'),
 ('ul', [
  "**La posizione**: si sposta con il suo genitore.",
  "**La rotazione**: gira intorno al suo genitore.",
  "**La dimensione**: cresce e rimpicciolisce con lui.",
  "**Lo specchio** (in 2D): quando l'eroe si volta per andare a sinistra, la sua spada passa dall'altra parte.",
 ]),
 ('p', "Funziona nell'editor e durante il gioco. Il figlio resta libero: i tuoi nodi possono sempre muoverlo, semplicemente viene anche portato con sé dal suo genitore."),
 ('tip', "**{N:Dupliquer}** un genitore copia anche i suoi figli. Se elimini un genitore, i suoi figli non vengono eliminati: salgono di un livello."),

 ('h2', "5. Mettere in ordine con i gruppi", 'groupes'),
 ('ul', [
  "Tocca un oggetto, poi **{N:Nouveau groupe}**: entra in un nuovo gruppo.",
  "Per aggiungere un altro oggetto, trascina la sua riga sul titolo del gruppo, oppure scegli il gruppo nel menu **{N:Groupe}** di **{N:Réglages}**.",
  "Tocca il titolo del gruppo per cambiargli nome, oppure **{N:Défaire}** per toglierlo (gli oggetti restano).",
  "L'occhio e il lucchetto del titolo nascondono o bloccano tutti gli oggetti del gruppo in una volta.",
  "La freccia **▼** ripiega il gruppo.",
 ]),

 ('h2', "Buono a sapersi", 'savoir'),
 ('ul', [
  "Un oggetto non può essere il genitore del proprio genitore: YopNext non lo propone.",
  "Un figlio non ha il menu **{N:Groupe}**: è sistemato insieme al suo genitore.",
  "Lo specchio seguito funziona in 2D, con un'immagine o una serie di immagini.",
  "Se il figlio si muove anche con la fisica (cade, rotola), viene tirato da tutti e due: per un figlio è meglio **{N:Décor (traversable)}**.",
 ]),

 ('h2', "Per andare oltre", 'plus'),
 ('p', "Tutte le impostazioni della finestra sono in [Le impostazioni di un oggetto](guide:objet). Per un oggetto fatto di più pezzi che si riutilizza, guarda [Creare un prefab](guide:prefab)."),
]
