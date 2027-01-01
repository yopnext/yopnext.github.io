"""Guide « La grille aimantée (2D) » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "La cuadrícula magnética en 2D en YopNext"
MENU = "La cuadrícula magnética (2D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Muestra una cuadrícula en tu escena 2D en YopNext: plataformas, trampas y decorados se pegan a las casillas, borde con borde, sin huecos. Tamaño, color e inicio ajustables."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 310."
PIED = "YopNext · La cuadrícula magnética (2D)"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "En una escena 2D, la cuadrícula magnética ayuda a poner los objetos rectos y borde con borde: plataformas, suelos, trampas, cajas. Durante el juego nunca se ve."),

 ('h2', "Activar la cuadrícula", 'allumer'),
 ('img', 'grille2d_1.jpg', "La cuadrícula encendida, con su ventana: el botón de cuadrícula está azul"),
 ('ol', [
  "Abre una escena 2D y toca el botón de cuadrícula, arriba, junto a **{N:Déplacer}**. Se pone azul y se abre la ventana.",
  "Toca un objeto para elegirlo. La ventana dice cuántas casillas ocupa.",
  "Arrástralo: se pega a la casilla más cercana.",
 ]),
 ('tip', "Activar la cuadrícula no mueve nada. La cruz cierra la ventana, pero la cuadrícula sigue activa: toca el botón de cuadrícula para volver a ver la ventana, y otra vez para desactivarla."),

 ('h2', "Poner, duplicar, agrandar", 'poser'),
 ('ul', [
  "**Arrastrar**: el lugar donde quedará el objeto se ve en azul. Su parte de abajo siempre queda en una línea: una caja pequeña toca de verdad el suelo.",
  "**{N:Dupliquer}**: la copia se pone justo al lado, en el primer lugar libre.",
  "**Tirar de un tirador**: el borde se para en una línea, el de enfrente no se mueve.",
  "**Añadir un objeto**: ya llega dentro de una casilla.",
 ]),
 ('img', 'grille2d_2.jpg', "Durante el gesto, la casilla es azul"),
 ('img', 'grille2d_3.jpg', "Una plataforma duplicada dos veces: ningún hueco"),

 ('h2', "Elegir el tamaño de las casillas", 'taille'),
 ('ul', [
  "**−** y **+**, o escribe un número en **{N:Cases (px)}**. 100 píxeles son 1 metro: la pantalla del juego tiene entonces 16 × 9 casillas.",
  "**{N:Comme l'objet}**: las casillas toman el tamaño del objeto elegido.",
  "**{N:Coller l'objet}**: pone el objeto elegido en la casilla más cercana. Práctico para un nivel ya empezado.",
  "**{N:Voir}** y **{N:Aimanter}** van por separado: puedes ver la cuadrícula sin que los objetos se peguen.",
 ]),
 ('tip', "Para llenar todo un nivel con el dedo, lee [Pintar un decorado (2D)](guide:pinceau-2d)."),

 ('h2', "Los otros ajustes", 'reglages'),
 ('img', 'grille2d_4.jpg', "Toca {N:Plus...} para verlo todo"),
 ('ul', [
  "**{N:Cases carrées}**: apágalo para elegir el ancho y el alto por separado.",
  "**{N:Couleur}**, **{N:Visibilité}** y **{N:Épaisseur}**: para ver bien la cuadrícula sobre tu decorado.",
  "**{N:Devant les objets}** o **{N:Derrière les objets}**: dónde se dibuja la cuadrícula.",
  "**{N:Au centre}**: una casilla en el centro de la escena, como las del nodo **{N:Placer sur la case}**. **{N:À l'objet}**: la cuadrícula empieza en el objeto elegido.",
  "**{N:Le dessin}**: el vacío alrededor de una imagen no cuenta. **{N:Toute l'image}**: sí cuenta.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El objeto se sale de su casilla**: su tamaño no es un número entero de casillas. Tira de un tirador o toca **{N:Comme l'objet}**.",
  "**Queda un hueco entre dos imágenes**: en **{N:Plus...}**, elige **{N:Le dessin}**.",
  "**Solo un lado encaja cuando agrando**: el objeto conserva sus proporciones. Apaga la cadena junto a **{N:Largeur, hauteur}**.",
  "**Los tiradores no se pegan**: el objeto está girado en diagonal.",
 ]),
 ('p', "En 3D, la cuadrícula también tiene pisos, pincel y rectángulo: lee [Construir con la cuadrícula (3D)](guide:grille)."),
]
