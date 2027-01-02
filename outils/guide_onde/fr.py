TITRE = 'Une onde de choc dans YopNext'
MENU = 'Une onde de choc'
SOUS_TITRE = 'Guide · avec des captures'
DESCRIPTION = "Dans YopNext, un seul nœud fait partir une onde de choc qui plie l'image, en 2D et en 3D : explosion, moteur de vaisseau, coup très fort. Avec l'exemple d'un vaisseau et de sa fumée noire."
DEPUIS = 'ℹ️ Pour YopNext, à partir de la version 321.'
PIED = 'YopNext · Une onde de choc'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "Un anneau part d'un objet, grandit et plie l'image derrière lui, comme si l'air se tordait. C'est parfait pour une explosion, un moteur de vaisseau ou un coup très fort. Il suffit d'un nœud, le même en 2D et en 3D."),
 ('img', 'onde_1.jpg', "L'onde plie le ciel autour du vaisseau"),

 ('h2', 'Lancer une onde', 'noeud'),
 ('ol', [
  'Dans les nœuds, ajoute un événement, par exemple **{N:Au clic sur un objet}**.',
  "Relie-le à **{N:Onde de choc}** (dans **{N:Particules et effets}**) et choisis l'objet d'où elle part.",
  "Touche **{N:▶  Jouer}**, puis touche l'objet : l'onde part.",
 ]),
 ('img', 'onde/{langue}/onde.png', 'Toucher le vaisseau lance une onde forte'),
 ('tip', "Tu n'as rien à poser dans la scène : l'onde part du milieu de l'objet. Elle reste là où elle est née, même si l'objet continue sa route."),

 ('h2', 'Les réglages', 'reglages'),
 ('ul', [
  '**La force** : {N:Légère}, {N:Normale}, {N:Forte} ou {N:Énorme}.',
  "**{N:Taille (m)}** : jusqu'où l'anneau s'étend autour de l'objet.",
  "**{N:Secondes}** : le temps qu'il met. Court, c'est un coup sec ; long, c'est une vague lente.",
  '**{N:Bords simples}** ou **{N:Bords colorés}** : avec des couleurs, le bord brille un peu comme un arc-en-ciel.',
 ]),

 ('h2', 'Un vaisseau et sa fumée noire', 'vaisseau'),
 ('p', "La fumée n'est pas dans ce nœud : c'est un effet de l'outil [Particules](guide:particules), attaché au vaisseau."),
 ('ol', [
  'Touche **{N:Outils}**, puis **{N:Particules...}**, et choisis le modèle **{N:Fumée}**.',
  "Sur la page **{N:Apparence}**, mets des couleurs presque noires et monte l'**{N:Opacité}**.",
  "Sur la page **{N:Mouvement}**, règle **{N:Direction}** vers l'arrière du vaisseau. En 3D, pousse plutôt **{N:Avant / arrière}** à fond vers l'arrière.",
  "Touche **{N:Enregistrer}**, puis **{N:Poser dans la scène}**, et place la fumée à l'arrière du vaisseau.",
  'Touche la fumée et, dans ses réglages, choisis le vaisseau dans **{N:Parent}** : elle le suit partout ([en savoir plus](guide:parents)).',
  'Pour des ondes régulières, relie **{N:Toutes les}** à **{N:Onde de choc}**, avec le vaisseau.',
 ]),
 ('img', 'onde_2.jpg', "Le même effet en 3D : les colonnes se plient au passage de l'onde"),

 ('h2', 'Si ça ne marche pas', 'souci'),
 ('ul', [
  "**On ne voit presque rien** : l'onde plie ce qui se trouve derrière elle. Sur un fond tout uni, il n'y a rien à plier. Ajoute un décor : des étoiles, des arbres, des murs.",
  "**Pas d'onde en 3D** : elle est coupée quand **{N:Qualité 3D}** est sur **{N:Basse}**, ou quand **{N:Automatique}** a baissé la qualité parce que l'appareil avait du mal. Ce réglage est dans les [réglages de la scène](guide:scene).",
  "**Mes boutons se plient aussi** : en 2D, l'onde plie toute l'image, boutons compris. En 3D, les boutons du HUD ne bougent pas.",
  "**Une onde disparaît d'un coup** : il y en a 6 au plus en même temps. La plus ancienne laisse sa place.",
 ]),

 ('h2', 'Pour aller plus loin', 'plus'),
 ('p', "Dans **{N:Exemples}**, ouvre « Le vaisseau sombre » : il montre l'onde et la fumée, en 2D puis en 3D."),
]
