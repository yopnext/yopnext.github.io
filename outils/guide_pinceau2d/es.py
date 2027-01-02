"""Guide « Peindre un décor (2D) » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Pintar un decorado en 2D en YopNext: pincel, rectángulo y goma"
MENU = "Pintar un decorado (2D)"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Pinta con el dedo el decorado de tu juego 2D en YopNext: pincel, rectángulo y goma, casilla a casilla. Cada imagen puede ser un simple fondo, un suelo sólido o un objeto para recoger."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 328."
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
 ('att', "**Atención: lo que pintas como {N:Objet} NO va a la capa.** Todo se explica en [Las capas](guide:pinceau-2d#calques)."),
 ('p', "Con la barra abierta, lo sólido tiene un contorno naranja y los objetos uno violeta. Estos colores nunca se ven durante el juego. Cada imagen conserva su elección."),
 ('tip', "**Esta elección vale para las próximas imágenes que pintes.** Si cambias el ladrillo de **{N:Décor}** a **{N:Solide}**, los ladrillos ya pintados no cambian: serán sólidos los nuevos. Para los antiguos, lee [Cambiar lo que ya está pintado](guide:pinceau-2d#changer)."),

 ('h2', "Cambiar lo que ya está pintado", 'changer'),
 ('img', 'pinceau2d_3.jpg', "El primer ladrillo es ahora fondo, los otros dos siguen sólidos"),
 ('ol', [
  "Toca la imagen en la barra, luego **{N:Décor}**, **{N:Solide}** u **{N:Objet}**. Todavía no cambia nada en la escena.",
  "Pasa el dedo por las piezas que quieres cambiar: solo cambian esas.",
  "O toca **{N:Tout changer (%1)}**: cambian todas las piezas de esa imagen. El número dice cuántas.",
 ]),
 ('tip', "Mira el contorno naranja: si desaparece, el héroe ya puede atravesar la pieza."),

 ('h2', "Pintar con una lámina de imágenes", 'planche'),
 ('p', "Una lámina es una imagen grande llena de dibujos pequeños: suelos, árboles, casas. YopNext la recorta solo."),
 ('img', 'pinceau2d_4.jpg', "El árbol se toma entero de la lámina y se pinta sobre los ladrillos"),
 ('ol', [
  "Toca la casilla **{N:Planche}** de la barra y elige tu imagen. También puedes importar una.",
  "La lámina se abre al lado de la escena, o encima de la barra si tienes la pantalla en vertical. Toca un dibujo: se toma entero, aunque ocupe varios cuadros.",
  "Pinta enseguida en la escena. La lámina sigue abierta hasta que toques su cruz.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Una zona de tres cuadros tomada con un solo gesto y pintada con un solo toque"),
 ('ul', [
  "**Desliza sobre la lámina**: se toma toda la zona, como una sola imagen grande.",
  "**{N:Carreau}**: si el recorte no encaja, cambia el tamaño con − y +. **{N:Écart}** sirve cuando hay un espacio vacío entre los dibujos.",
  "**{N:Garder dans le bandeau}**: el dibujo elegido se guarda en la barra, para encontrarlo con la lámina cerrada. **{N:Enlever du bandeau}** lo quita.",
 ]),
 ('tip', "Un cuadro lleno, como la tierra, empieza como **{N:Solide}**; un árbol o una flor, como **{N:Décor}**. Puedes elegir otra cosa antes de pintar."),

 ('h2', "Las capas: delante o detrás", 'calques'),
 ('p', "Una capa es como una hoja transparente: pintas el fondo en una y el suelo en otra. El pincel, el rectángulo y la goma solo actúan en la capa elegida, sin dañar las demás."),
 ('att', "**LO QUE PINTAS COMO {N:Objet} NO VA A LA CAPA.** Algunas imágenes, como la pelota o la margarita, empiezan solas como **{N:Objet}**. Para pintar en la capa, toca antes **{N:Décor}** o **{N:Solide}**."),
 ('img', 'pinceau2d_7.jpg', "Pintada como objeto, la margarita queda aparte: no está en la capa «Sol» (suelo), y el mensaje lo dice"),
 ('img', 'pinceau2d_6.jpg', "La ventana de las capas: lo que está arriba en la lista pasa delante, y el nombre del héroe muestra su lugar"),
 ('ol', [
  "En la barra, toca el botón naranja **{N:Calque : %1}**: se abre la lista.",
  "Toca el nombre de una capa para pintar en ella. Su nombre aparece en la barra.",
  "Para añadir una, toca **+** al lado del botón naranja, o **+ {N:Calque}** al final de la lista.",
 ]),
 ('ul', [
  "**El ojo**: oculta la capa mientras pintas. En el juego se ve igualmente.",
  "**El candado**: protege la capa, el pincel y la goma ya no la tocan.",
  "**▲ y ▼**: pasan la capa delante o detrás, también respecto al héroe.",
  "**El lápiz**: cambia su nombre.",
  "**La papelera**: elimina la capa y todo lo que tiene pintado. ↶ la recupera.",
 ]),
 ('tip', "La ventana **{N:Calques}** se mueve por su título y se agranda por sus bordes. **−** la reduce, y la próxima vez vuelve al mismo sitio."),
 ('tip', "Pintar sobre una imagen de la misma capa la reemplaza. Para poner una flor delante de un muro sin borrarlo, píntala en otra capa."),
 ('tip', "Para mover una capa entera, cierra la barra, toca su nombre en la lista de objetos de la escena y arrástrala."),

 ('h2', "Apartar la barra", 'bandeau'),
 ('ul', [
  "**Las cuatro flechas, a la izquierda**: deslízalas para mover la barra. Un simple toque la lleva arriba o abajo de la pantalla.",
  "**La flecha en diagonal, a la derecha**: tira de ella para agrandar la barra y ver más imágenes. Un simple toque también funciona.",
  "**El triángulo**: se pliega, para ver mejor la escena.",
  "**La cruz**: se cierra. Para seguir más tarde, toca tu **{N:Décor peint}** en la escena y luego **{N:Peindre...}** en sus ajustes.",
 ]),

 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**Mi dibujo no está en la capa**: está pintado como **{N:Objet}**. Elige **{N:Décor}** o **{N:Solide}** y pinta de nuevo.",
  "**No se pinta nada**: la capa elegida está oculta o protegida. Abre la lista y toca su ojo o su candado.",
  "**El héroe atraviesa el suelo**: no tiene contorno naranja. Elige su imagen, toca **{N:Solide}** y luego **{N:Tout changer (%1)}**.",
  "**El héroe choca con un árbol**: es lo contrario, elige **{N:Décor}** para ese árbol.",
  "**El dedo mueve la vista en lugar de pintar**: no hay ninguna herramienta encendida. Toca **{N:Pinceau}**.",
  "**No puedo recoger una moneda**: está pintada como fondo. Elige **{N:Objet}** y usa el nodo **{N:Quand se touchent}**.",
 ]),
 ('p', "En 3D, la cuadrícula tiene su propio pincel: lee [Construir con la cuadrícula (3D)](guide:grille)."),
]
