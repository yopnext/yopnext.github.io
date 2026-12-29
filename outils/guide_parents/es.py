"""Guide « Parents, enfants et groupes » (YopNext), langue es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Padres, hijos y grupos"
MENU = "Padres y grupos"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "En YopNext, un objeto puede tener un padre: la espada sigue al héroe, la barra de vida sigue al enemigo. Los grupos ordenan la lista de objetos y se ocultan o se bloquean con un solo toque."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 294."
PIED = "YopNext · Padres y grupos"
BLOCS = [

 ('h2', "Para qué sirve", 'but'),
 ('p', "Un **hijo** sigue a su **padre**: cuando el padre se mueve, gira, crece o se da la vuelta, el hijo hace lo mismo. Es perfecto para una espada en la mano de un héroe, un sombrero, una barra de vida encima de un enemigo o las llamas de una nave."),
 ('p', "Un **grupo** no mueve nada: sirve para ordenar la lista de objetos, como una carpeta."),

 ('h2', "1. Dar un padre a un objeto", 'parent'),
 ('p', "Hay dos maneras, elige la que más te guste."),
 ('ul', [
  "**Con el menú**: toca el objeto, abre **{N:Réglages}** y luego la parte **{N:Place}**. Abajo del todo, el menú **{N:Parent}** muestra los objetos de la escena: toca el que debe ser el padre.",
  "**Arrastrando**: en **{N:Objets de la scène}**, deja el dedo un momento sobre una línea y luego arrástrala sobre el objeto que debe ser su padre. Una pequeña etiqueta te dice lo que va a pasar.",
 ]),
 ('img', 'parents_1.jpg', "Se arrastra «Sol 2» sobre «Plateforme»: la etiqueta lo anuncia. A la derecha, el menú {N:Parent}"),
 ('tip', "¿Un error? Toca **↶**: todo vuelve a estar como antes."),

 ('h2', "2. Leer la lista de objetos", 'liste'),
 ('ul', [
  "Un hijo está escrito debajo de su padre, un poco a la derecha, con una pequeña esquina **└**.",
  "La flecha **▼** delante de un padre pliega sus hijos, para ganar sitio. Tócala otra vez para volver a verlos.",
  "Un hijo también puede tener sus propios hijos.",
 ]),

 ('h2', "3. Quitar un padre", 'enlever'),
 ('p', "En el menú **{N:Parent}**, elige **{N:(aucun)}**. O arrastra la línea del hijo a un sitio vacío de la lista: la etiqueta dice **{N:libre}**."),
 ('img', 'parents_2.jpg', "El menú {N:Parent} abierto: {N:(aucun)} quita el padre"),

 ('h2', "4. Lo que sigue el hijo", 'suit'),
 ('ul', [
  "**La posición**: se mueve con su padre.",
  "**El giro**: gira alrededor de su padre.",
  "**El tamaño**: crece y encoge con él.",
  "**El espejo** (en 2D): cuando el héroe se da la vuelta para ir a la izquierda, su espada pasa al otro lado.",
 ]),
 ('p', "Esto funciona en el editor y durante el juego. El hijo sigue siendo libre: tus nodos todavía pueden moverlo, simplemente su padre lo lleva consigo además."),
 ('tip', "**{N:Dupliquer}** un padre copia también sus hijos. Si borras un padre, sus hijos no se borran: suben un nivel."),

 ('h2', "5. Ordenar con grupos", 'groupes'),
 ('ul', [
  "Toca un objeto y luego **{N:Nouveau groupe}**: entra en un grupo nuevo.",
  "Para añadir otro objeto, arrastra su línea sobre el título del grupo, o elige el grupo en el menú **{N:Groupe}** de **{N:Réglages}**.",
  "Toca el título del grupo para cambiar su nombre, o **{N:Défaire}** para quitarlo (los objetos se quedan).",
  "El ojo y el candado del título ocultan o bloquean todos los objetos del grupo de una vez.",
  "La flecha **▼** pliega el grupo.",
 ]),

 ('h2', "Conviene saber", 'savoir'),
 ('ul', [
  "Un objeto no puede ser el padre de su propio padre: YopNext no lo propone.",
  "Un hijo no tiene menú **{N:Groupe}**: se guarda con su padre.",
  "El espejo que se sigue funciona en 2D, con una imagen o una serie de imágenes.",
  "Si el hijo también se mueve con la física (cae, rueda), tiran de él los dos: es mejor elegir **{N:Décor (traversable)}** para un hijo.",
 ]),

 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Todos los ajustes de la ventana están en [Los ajustes de un objeto](guide:objet). Para un objeto hecho de varias piezas que se vuelve a usar, mira [Crear un prefab](guide:prefab)."),
]
