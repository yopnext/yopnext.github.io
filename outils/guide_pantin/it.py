"""Guide « Le pantin physique » (YopNext), langue it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Il burattino fisico"
MENU = "Burattino fisico"
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = "Collegare delle immagini tra loro in YopNext per fare un buggy, una gru, un ponte o una bambola di pezza: ruote, molle, corde, motori, prova con il dito e nodi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 302."
PIED = "YopNext · Burattino fisico"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Un burattino fisico è fatto di più immagini collegate tra loro. Cadono, rotolano e dondolano per davvero. Puoi fare un buggy, una gru, un ponte, una bambola di pezza... È per le scene 2D."),
 ('img', 'pantin_1.jpg', "Lo strumento Burattino: i pezzi a sinistra, i legami in basso, le regolazioni a destra"),
 ('tip', "Per un personaggio che animi tu (camminare, salutare), scegli invece **{N:Animé}**."),
 ('h2', "1. Aggiungere i pezzi", 'pieces'),
 ('ol', [
  "Tocca **{N:Outils}**, poi **{N:Pantin...}** In alto a sinistra, scegli **{N:Physique}**.",
  "Tocca **{N:Ajouter des morceaux}** e scegli le tue immagini, oppure prendile dal tuo dispositivo con **{N:Importer...}** Serve un'immagine per pezzo: telaio, ruota, testa...",
  "Trascina i pezzi per montarli. Due pezzi che si toccano devono sovrapporsi un po'.",
 ]),
 ('tip', "Hai una sola immagine? **{N:Découper un personnage}** la taglia a pezzi."),
 ('h2', "2. Collegare i pezzi", 'liaisons'),
 ('p', "Apri la scheda **{N:Physique}**. Tocca un legame in basso, poi il punto in cui due pezzi si sovrappongono. Per la molla, la corda e la carrucola, trascina il dito da un pezzo all'altro."),
 ('img', 'pantin/{langue}/liaisons.jpg', "L'esempio «Tutti i legami»: un legame per casella"),
 ('table', ["Legame", "Cosa fa", "Per fare"], [
  ["{N:Charnière}", "Il pezzo ruota attorno a un punto.", "Un braccio, una porta"],
  ["{N:Soudure}", "I due pezzi restano attaccati. Con **{N:Souple}**, dondolano un po'.", "Una testa sul collo"],
  ["{N:Ressort}", "Si allunga, si stringe e torna.", "Un ammortizzatore"],
  ["{N:Corde}", "Trattiene il pezzo senza spingerlo.", "Una palla da demolizione, una lanterna"],
  ["{N:Roue}", "Il pezzo rotola, con sospensione e motore.", "Un'auto"],
  ["{N:Glissière}", "Il pezzo scorre lungo una linea.", "Un ascensore, un pistone"],
  ["{N:Poulie}", "Quando un pezzo sale, l'altro scende.", "Un contrappeso"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** collega da solo i pezzi che si sovrappongono. Un pezzo rotondo diventa una ruota."),
 ('h2', "3. Regolare", 'regler'),
 ('p', "Tocca il cerchio di un legame, o un pezzo: le sue regolazioni appaiono a destra."),
 ('ul', [
  "**{N:Moteur}**: la ruota o la cerniera gira da sola. Una cerniera può anche puntare a un angolo, come il braccio di una gru.",
  "**{N:Raideur}** e **{N:Amortissement (%)}**: più è rigido, meno si schiaccia; più è smorzato, prima smette di rimbalzare.",
  "**{N:Peut casser}**: il legame cede se l'urto è troppo forte.",
  "**{N:Fixe}**: il pezzo non si muove più, gli altri si muovono attorno.",
  "**{N:Poids}**, **{N:Rebond (%)}** e **{N:Frottement}** si regolano per ogni pezzo. Con più attrito, una ruota aderisce meglio alla strada.",
  "**{N:Se prend au doigt}**: questa regolazione si vede quando nulla è selezionato. Su **{N:Oui}**, il giocatore afferra i pezzi durante il gioco, anche più di uno alla volta.",
 ]),
 ('img', 'pantin_2.jpg', "Il motore della ruota anteriore: velocità e forza"),
 ('h2', "4. Provare, poi posare", 'essayer'),
 ('ol', [
  "Tocca **{N:Essayer}**. Afferra un pezzo con il dito e tira. **{N:Ralenti}** mostra bene cosa succede, **{N:Secouer}** controlla che tutto regga.",
  "Tocca **{N:Arrêter}**, correggi se serve, poi tocca **{N:Enregistrer}**.",
  "Tocca **{N:Poser dans la scène}**. Serve anche un terreno: un oggetto il cui comportamento è **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Durante la prova, il buggy corre su un terreno accidentato"),
 ('h2', "5. Comandarlo con i nodi", 'noeuds'),
 ('p', "Quattro nodi sono fatti per lui. Li trovi nella famiglia **{N:Physique}**, sotto **{N:Pantin physique}**. In **{N:Pièce (vide : toutes)}**, scrivi il nome di un pezzo, o lascia vuoto per tutti."),
 ('img', 'pantin/{langue}/rouler.png', "Il buggy avanza finché si tiene premuto il pulsante destro"),
 ('ul', [
  "**{N:Moteur du pantin}**: la velocità, in giri al secondo. Un numero negativo fa andare indietro, 0 spegne il motore. Se la cerniera punta a un angolo, scrivi quell'angolo.",
  "**{N:Casser une liaison (pantin)}**: il pezzo si stacca.",
  "**{N:Changer une pièce (pantin)}**: mostrare, nascondere, ingrandire o appesantire un pezzo.",
  "**{N:Régler une liaison (pantin)}**: cambiare la rigidità, lo smorzamento o la forza del motore.",
 ]),
 ('tip', "Nello strumento, il motore deve essere su **{N:Oui}**, altrimenti **{N:Moteur du pantin}** non fa nulla. Metti la sua velocità a 0 perché il buggy aspetti il giocatore."),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Il legame non si posa**: tocca un punto in cui due pezzi si sovrappongono.",
  "**Un pezzo cade da solo**: nessun legame lo tiene.",
  "**Tutto cade nel vuoto**: il terreno non è **{N:Solide (ne bouge pas)}**.",
  "**L'auto non avanza**: aumenta **{N:Force du moteur}**, o l'attrito delle ruote.",
  "**Mancano dei pezzi**: un burattino fisico ne ha al massimo 24.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri «Tutti i legami» per afferrare tutto con il dito, e «L'officina del buggy» per vedere un gioco completo. Per attaccare due oggetti normali, c'è anche il nodo **{N:Relier}**."),
]
