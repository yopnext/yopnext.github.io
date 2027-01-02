TITRE = 'Una onda de choque en YopNext'
MENU = 'Una onda de choque'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'En YopNext, un solo nodo lanza una onda de choque que dobla la imagen, en 2D y en 3D: explosión, motor de nave, golpe muy fuerte. Con el ejemplo de una nave y su humo negro.'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 321.'
PIED = 'YopNext · Una onda de choque'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Un anillo sale de un objeto, crece y dobla la imagen que hay detrás, como si el aire se retorciera. Es perfecto para una explosión, el motor de una nave o un golpe muy fuerte. Basta con un nodo, el mismo en 2D y en 3D.'),
 ('img', 'onde_1.jpg', 'La onda dobla el cielo alrededor de la nave'),

 ('h2', 'Lanzar una onda', 'noeud'),
 ('ol', [
  'En los nodos, añade un evento, por ejemplo **{N:Au clic sur un objet}**.',
  'Conéctalo a **{N:Onde de choc}** (en **{N:Particules et effets}**) y elige el objeto del que sale.',
  'Toca **{N:▶  Jouer}** y luego toca el objeto: la onda sale.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Tocar la nave lanza una onda fuerte'),
 ('tip', 'No tienes que poner nada en la escena: la onda sale del centro del objeto. Se queda donde nació, aunque el objeto siga su camino.'),

 ('h2', 'Los ajustes', 'reglages'),
 ('ul', [
  '**La fuerza**: {N:Légère}, {N:Normale}, {N:Forte} o {N:Énorme}.',
  '**{N:Taille (m)}**: hasta dónde se extiende el anillo alrededor del objeto.',
  '**{N:Secondes}**: el tiempo que tarda. Corto es un golpe seco; largo es una ola lenta.',
  '**{N:Bords simples}** o **{N:Bords colorés}**: con colores, el borde brilla un poco como un arcoíris.',
 ]),

 ('h2', 'Una nave y su humo negro', 'vaisseau'),
 ('p', 'El humo no está en este nodo: es un efecto de la herramienta [Partículas](guide:particules), unido a la nave.'),
 ('ol', [
  'Toca **{N:Outils}**, luego **{N:Particules...}**, y elige el modelo **{N:Fumée}**.',
  'En la página **{N:Apparence}**, pon colores casi negros y sube la **{N:Opacité}**.',
  'En la página **{N:Mouvement}**, orienta **{N:Direction}** hacia la parte trasera de la nave. En 3D, lleva mejor **{N:Avant / arrière}** hasta el fondo hacia atrás.',
  'Toca **{N:Enregistrer}**, luego **{N:Poser dans la scène}**, y coloca el humo en la parte trasera de la nave.',
  'Toca el humo y, en sus ajustes, elige la nave en **{N:Parent}**: la sigue a todas partes ([saber más](guide:parents)).',
  'Para ondas regulares, conecta **{N:Toutes les}** a **{N:Onde de choc}**, con la nave.',
 ]),
 ('img', 'onde_2.jpg', 'El mismo efecto en 3D: las columnas se doblan al pasar la onda'),

 ('h2', 'Si no funciona', 'souci'),
 ('ul', [
  '**Casi no se ve nada**: la onda dobla lo que hay detrás de ella. Sobre un fondo liso no hay nada que doblar. Añade un decorado: estrellas, árboles, paredes.',
  '**No hay onda en 3D**: se apaga cuando **{N:Qualité 3D}** está en **{N:Basse}**, o cuando **{N:Automatique}** ha bajado la calidad porque al dispositivo le costaba. Este ajuste está en los [ajustes de la escena](guide:scene).',
  '**Mis botones también se doblan**: en 2D, la onda dobla toda la imagen, botones incluidos. En 3D, los botones del HUD no se mueven.',
  '**Una onda desaparece de golpe**: hay 6 como máximo a la vez. La más antigua deja su sitio.',
 ]),

 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'En **{N:Exemples}**, abre «La nave oscura»: muestra la onda y el humo, en 2D y luego en 3D.'),
]
