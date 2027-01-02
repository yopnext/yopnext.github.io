TITRE = "Un'onda d'urto in YopNext"
MENU = "Un'onda d'urto"
SOUS_TITRE = 'Guida · con schermate'
DESCRIPTION = "In YopNext basta un nodo per lanciare un'onda d'urto che piega l'immagine, in 2D e in 3D: esplosione, motore di un'astronave, colpo fortissimo. Con l'esempio di una nave e del suo fumo nero."
DEPUIS = 'ℹ️ Per YopNext, a partire dalla versione 321.'
PIED = "YopNext · Un'onda d'urto"
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "Un anello parte da un oggetto, cresce e piega l'immagine dietro di sé, come se l'aria si torcesse. È perfetto per un'esplosione, il motore di una nave o un colpo fortissimo. Basta un nodo, lo stesso in 2D e in 3D."),
 ('img', 'onde_1.jpg', "L'onda piega il cielo intorno alla nave"),

 ('h2', "Lanciare un'onda", 'noeud'),
 ('ol', [
  'Nei nodi, aggiungi un evento, per esempio **{N:Au clic sur un objet}**.',
  "Collegalo a **{N:Onde de choc}** (in **{N:Particules et effets}**) e scegli l'oggetto da cui parte.",
  "Tocca **{N:▶  Jouer}**, poi tocca l'oggetto: l'onda parte.",
 ]),
 ('img', 'onde/{langue}/onde.png', "Toccare la nave lancia un'onda forte"),
 ('tip', "Non devi mettere niente nella scena: l'onda parte dal centro dell'oggetto. Resta dove è nata, anche se l'oggetto continua per la sua strada."),

 ('h2', 'Le impostazioni', 'reglages'),
 ('ul', [
  '**La forza**: {N:Légère}, {N:Normale}, {N:Forte} o {N:Énorme}.',
  "**{N:Taille (m)}**: fin dove si allarga l'anello intorno all'oggetto.",
  "**{N:Secondes}**: quanto tempo ci mette. Breve è un colpo secco; lungo è un'onda lenta.",
  "**{N:Bords simples}** o **{N:Bords colorés}**: con i colori, il bordo brilla un po' come un arcobaleno.",
 ]),

 ('h2', 'Una nave e il suo fumo nero', 'vaisseau'),
 ('p', 'Il fumo non è in questo nodo: è un effetto dello strumento [Particelle](guide:particules), attaccato alla nave.'),
 ('ol', [
  'Tocca **{N:Outils}**, poi **{N:Particules...}**, e scegli il modello **{N:Fumée}**.',
  "Nella pagina **{N:Apparence}**, metti colori quasi neri e alza l'**{N:Opacité}**.",
  'Nella pagina **{N:Mouvement}**, punta **{N:Direction}** verso il retro della nave. In 3D, sposta invece **{N:Avant / arrière}** tutto verso il retro.',
  'Tocca **{N:Enregistrer}**, poi **{N:Poser dans la scène}**, e metti il fumo dietro la nave.',
  'Tocca il fumo e, nelle sue impostazioni, scegli la nave in **{N:Parent}**: la segue ovunque ([per saperne di più](guide:parents)).',
  'Per onde regolari, collega **{N:Toutes les}** a **{N:Onde de choc}**, con la nave.',
 ]),
 ('img', 'onde_2.jpg', "Lo stesso effetto in 3D: le colonne si piegano al passaggio dell'onda"),

 ('h2', 'Se non funziona', 'souci'),
 ('ul', [
  "**Non si vede quasi niente**: l'onda piega quello che c'è dietro di lei. Su uno sfondo a tinta unita non c'è niente da piegare. Aggiungi uno scenario: stelle, alberi, muri.",
  '**Nessuna onda in 3D**: è spenta quando **{N:Qualité 3D}** è su **{N:Basse}**, o quando **{N:Automatique}** ha abbassato la qualità perché il dispositivo faticava. Questa opzione è nelle [impostazioni della scena](guide:scene).',
  "**Anche i miei pulsanti si piegano**: in 2D, l'onda piega tutta l'immagine, pulsanti compresi. In 3D, i pulsanti dell'HUD non si muovono.",
  "**Un'onda sparisce di colpo**: ce ne sono al massimo 6 insieme. La più vecchia lascia il posto.",
 ]),

 ('h2', 'Per andare oltre', 'plus'),
 ('p', "In **{N:Exemples}**, apri «La nave oscura»: mostra l'onda e il fumo, in 2D e poi in 3D."),
]
