"""Guide « Peindre un décor (2D) » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Pintar un decorado en 2D en YopNext: pincel, rectángulo y goma"
MENU = "Pintar un decorado (2D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Pinta con el dedo el decorado de tu juego 2D en YopNext: pincel, rectángulo y goma, casilla a casilla. Cada imagen puede ser un simple fondo, un suelo sólido o un objeto para recoger."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 314."
PIED = "YopNext · Pintar un decorado (2D)"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "En lugar de colocar las imágenes una por una, las pintas con el dedo: un suelo, un muro o una fila de monedas de un solo gesto. Y eliges lo que el héroe puede atravesar o no."),

 ('h2', "Abrir el pincel", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "La barra de abajo: las herramientas y luego tus imágenes"),
 ('ol', [
  "En una escena 2D, toca **{N:+ Ajouter...}**, luego **{N:Outils}**, **{N:Pinceau de décor}** y **{N:Ajouter}**.",
  "La cuadrícula se enciende y se abre una barra en la parte de abajo de la pantalla.",
  "Toca una imagen. Para añadir una nueva, toca la primera casilla de la barra.",
 ]),
 ('tip', "Otro camino: la ventana de la cuadrícula tiene un botón **{N:Peindre avec cette grille...}**. Para elegir el tamaño de las casillas, lee [La cuadrícula magnética (2D)](guide:grille-2d)."),

 ('h2', "Pintar, rellenar, borrar", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "El muro de piedra se dibuja durante el gesto, con su tamaño en casillas"),
 ('ul', [
  "**{N:Pinceau}**: toca una casilla, o desliza el dedo para rellenar varias.",
  "**{N:Rectangle}**: desliza de una esquina a la otra y se rellena todo el interior.",
  "**{N:Gomme}**: desliza sobre lo pintado para quitarlo. Lo que colocaste de otra forma no corre peligro.",
  "**−** y **+**: una imagen grande, como un árbol, puede ocupar varias casillas.",
 ]),
 ('tip', "Desliza con dos dedos para mover la vista, y toca ↶ para deshacer el último gesto."),

 ('h2', "¿Fondo, sólido u objeto?", 'choix'),
 ('p', "Antes de pintar, elige lo que hará la imagen:"),
 ('ul', [
  "**{N:Décor}**: el héroe pasa por delante, nada lo bloquea. Para un árbol, un arbusto, una flor.",
  "**{N:Solide}**: el héroe camina encima y choca con él. Para un suelo o un muro.",
  "**{N:Objet}**: cada casilla se convierte en un objeto de verdad, para una moneda que se recoge o un enemigo. Ajusta bien el primero (su tag, su comportamiento): los siguientes son copias suyas.",
 ]),
 ('p', "Con la barra abierta, lo sólido tiene un contorno naranja y los objetos uno violeta. Estos colores nunca se ven durante el juego. Cada imagen conserva su elección."),

 ('h2', "Cambiar lo que ya está pintado", 'changer'),
 ('img', 'pinceau2d_3.jpg', "El primer ladrillo es ahora fondo, los otros dos siguen sólidos"),
 ('ol', [
  "Toca la imagen en la barra, luego **{N:Décor}**, **{N:Solide}** u **{N:Objet}**. Todavía no cambia nada en la escena.",
  "Pasa el dedo por las piezas que quieres cambiar: solo cambian esas.",
  "O toca **{N:Tout changer (%1)}**: cambian todas las piezas de esa imagen. El número dice cuántas.",
 ]),
 ('tip', "Mira el contorno naranja: si desaparece, el héroe ya puede atravesar la pieza."),

 ('h2', "Apartar la barra", 'bandeau'),
 ('ul', [
  "**Las dos flechas**: la barra pasa arriba o abajo de la pantalla.",
  "**El triángulo**: se pliega, para ver mejor la escena.",
  "**La cruz**: se cierra. Para seguir más tarde, toca tu **{N:Décor peint}** en la escena y luego **{N:Peindre...}** en sus ajustes.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El héroe atraviesa el suelo**: no tiene contorno naranja. Elige su imagen, toca **{N:Solide}** y luego **{N:Tout changer (%1)}**.",
  "**El héroe choca con un árbol**: es lo contrario, elige **{N:Décor}** para ese árbol.",
  "**El dedo mueve la vista en lugar de pintar**: no hay ninguna herramienta encendida. Toca **{N:Pinceau}**.",
  "**No puedo recoger una moneda**: está pintada como fondo. Elige **{N:Objet}** y usa el nodo **{N:Quand se touchent}**.",
 ]),
 ('p', "En 3D, la cuadrícula tiene su propio pincel: lee [Construir con la cuadrícula (3D)](guide:grille)."),
]
