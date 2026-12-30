"""Guide « Un décor en parallaxe » (YopNext), langue it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Uno sfondo in parallasse"
MENU = "Sfondo in parallasse"
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = "Dare profondità a uno sfondo 2D in YopNext: le montagne sono sfocate e si muovono piano, il terreno scorre veloce. Due cursori, nessun nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 303."
PIED = "YopNext · Sfondo in parallasse"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Guarda dal finestrino di un treno: gli alberi passano veloci, le montagne si muovono appena. Uno sfondo in **parallasse** fa lo stesso, e il tuo gioco 2D acquista subito profondità. Un po' di sfocatura su ciò che è lontano rafforza l'effetto."),
 ('img', 'parallaxe_1.jpg', "Lo stesso sfondo durante il gioco: montagne e foglie sfocate, l'eroe nitido"),
 ('h2', "1. Preparare le immagini", 'images'),
 ('ol', [
  "Serve un'immagine per ogni livello: cielo, montagne, colline, terreno... Tranne che per il cielo, lo sfondo dell'immagine deve essere trasparente.",
  "Mettile nella scena e ordinale con **Z**: il numero più grande sta davanti.",
  "Usa immagini più larghe dello schermo, oppure metti due copie una accanto all'altra.",
 ]),
 ('h2', "2. Regolare ogni livello", 'regler'),
 ('p', "Tocca un'immagine e apri **{N:Réglages}**, parte **{N:Apparence}**. Sotto l'opacità ci sono due cursori:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = immagine nitida, 60 = molto sfocata. Il risultato si vede subito nella scena.",
  "**{N:Défilement : %1 %}**: 0 = l'immagine scorre come il terreno, 100 = resta ferma sullo schermo, come un cielo. Si vede durante il gioco.",
 ]),
 ('img', 'parallaxe_2.jpg', "Le montagne sono scelte: sfocatura 8, scorrimento 85"),
 ('h2', "Valori per cominciare", 'valeurs'),
 ('table', ["Livello", "Sfocatura", "Scorrimento"], [
  ["Cielo", '0', '100'],
  ["Montagne", '8', '85'],
  ["Colline", '4', '60'],
  ["Alberi", '2', '30'],
  ["Terreno ed eroe", '0', '0'],
  ["Foglie davanti a tutto", '12', '0'],
 ]),
 ('tip', "Più è lontano, più i due numeri sono grandi. Poi regola a occhio."),
 ('h2', "3. Far muovere la telecamera", 'camera'),
 ('p', "Se la telecamera non si muove, non scorre nulla. Apri **{N:Réglages de la scène...}**, scheda **{N:Caméra}**, e scegli il tuo eroe in **{N:Suivre l'objet}**. Tocca **{N:▶  Jouer}** e vai avanti."),
 ('h2', "Cambiare la sfocatura durante il gioco", 'noeuds'),
 ('p', "I cursori danno i valori iniziali. Durante il gioco, il nodo **{N:Flou de l'objet}** cambia la sfocatura e il nodo **{N:Défilement du décor}** cambia lo scorrimento. Quando fermi il gioco, le tue impostazioni tornano."),
 ('tip', "Una nuvola può scorrere e avanzare da sola: dalle il modo di muoversi **{N:Patrouille}** con una gravità di 0."),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Non vedo i cursori**: ci sono per un'immagine in 2D, non per una forma, un testo, un pulsante o un oggetto 3D.",
  "**Manca lo scorrimento**: togli la spunta a **{N:Fixé à l'écran}**.",
  "**Non scorre nulla**: la telecamera non si muove, guarda il passo 3.",
  "**Si vede il bordo di un'immagine**: usa un'immagine più larga o aggiungi una copia accanto.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "L'esempio «Prova parallasse», in **{N:Exemples}**, contiene questo sfondo. Le altre impostazioni sono in [Le impostazioni di un oggetto](guide:objet) e [Le impostazioni della scena](guide:scene)."),
]
