"""Guide « Un décor en parallaxe » (YopNext), langue es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Un fondo con paralaje"
MENU = "Fondo con paralaje"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Dar profundidad a un fondo 2D en YopNext: las montañas se ven borrosas y se mueven despacio, el suelo se desplaza rápido. Dos controles, ningún nodo."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 303."
PIED = "YopNext · Fondo con paralaje"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Mira por la ventana de un tren: los árboles pasan rápido, las montañas apenas se mueven. Un fondo con **paralaje** hace lo mismo, y tu juego 2D gana profundidad al instante. Un poco de desenfoque en lo que está lejos refuerza el efecto."),
 ('img', 'parallaxe_1.jpg', "El mismo fondo durante el juego: montañas y hojas borrosas, el héroe nítido"),
 ('h2', "1. Preparar las imágenes", 'images'),
 ('ol', [
  "Hace falta una imagen por capa: cielo, montañas, colinas, suelo... Salvo en el cielo, el fondo de la imagen debe ser transparente.",
  "Colócalas en la escena y ordénalas con **Z**: el número más grande va delante.",
  "Usa imágenes más anchas que la pantalla, o pon dos copias una al lado de la otra.",
 ]),
 ('h2', "2. Ajustar cada capa", 'regler'),
 ('p', "Toca una imagen y abre **{N:Réglages}**, parte **{N:Apparence}**. Debajo de la opacidad hay dos controles:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = imagen nítida, 60 = muy borrosa. El resultado se ve enseguida en la escena.",
  "**{N:Défilement : %1 %}**: 0 = la imagen se desplaza como el suelo, 100 = no se mueve en la pantalla, como un cielo. Se ve durante el juego.",
 ]),
 ('img', 'parallaxe_2.jpg', "Las montañas están elegidas: desenfoque 8, desplazamiento 85"),
 ('h2', "Valores para empezar", 'valeurs'),
 ('table', ["Capa", "Desenfoque", "Desplazamiento"], [
  ["Cielo", '0', '100'],
  ["Montañas", '8', '85'],
  ["Colinas", '4', '60'],
  ["Árboles", '2', '30'],
  ["Suelo y héroe", '0', '0'],
  ["Hojas delante del todo", '12', '0'],
 ]),
 ('tip', "Cuanto más lejos, más grandes los dos números. Después, ajusta a ojo."),
 ('h2', "3. Mover la cámara", 'camera'),
 ('p', "Si la cámara no se mueve, nada se desplaza. Abre **{N:Réglages de la scène...}**, pestaña **{N:Caméra}**, y elige tu héroe en **{N:Suivre l'objet}**. Toca **{N:▶  Jouer}** y avanza."),
 ('h2', "Cambiar el desenfoque durante el juego", 'noeuds'),
 ('p', "Los controles dan los valores de inicio. Durante el juego, el nodo **{N:Flou de l'objet}** cambia el desenfoque y el nodo **{N:Défilement du décor}** cambia el desplazamiento. Al parar el juego, vuelven tus ajustes."),
 ('tip', "Una nube puede desplazarse y avanzar sola: dale la forma de moverse **{N:Patrouille}** con una gravedad de 0."),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**No veo los controles**: aparecen para una imagen en 2D, no para una forma, un texto, un botón o un objeto 3D.",
  "**Falta el desplazamiento**: desmarca **{N:Fixé à l'écran}**.",
  "**Nada se desplaza**: la cámara no se mueve, mira el paso 3.",
  "**Se ve el borde de una imagen**: usa una imagen más ancha o añade una copia al lado.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "El ejemplo «Prueba de paralaje», en **{N:Exemples}**, contiene este fondo. Los demás ajustes están en [Los ajustes de un objeto](guide:objet) y [Los ajustes de la escena](guide:scene)."),
]
