"""Guide « tableaux » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Las tablas de datos en YopNext"
MENU = "Tablas de datos"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Guardar los monstruos, las armas o los precios de una tienda en una tabla, y usarlos en el juego con los nodos de YopNext."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 304. Las capturas están en francés."
PIED = "YopNext · Tablas de datos"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Una tabla guarda información ordenada: una fila por monstruo, una columna por característica (vida, ataque...). Cambias un número en un solo sitio y todo el juego lo sigue. Muy práctico para enemigos, armas, una tienda o un quiz."),
 ('img', 'tableaux_1.jpg', "El ejemplo «Monstruos» de YopNext: 5 monstruos, 7 columnas"),
 ('h2', "Crear una tabla", 'creer'),
 ('ol', [
  "Toca **{N:Outils}** → **{N:Tableaux de données...}** y luego **{N:+ Nouveau tableau}**. Para practicar, toca mejor **{N:Créer l'exemple « Monstres »}**.",
  "Toca el **+** de arriba a la derecha para añadir una columna. Ponle un nombre y un tipo: **{N:Texte}**, **{N:Nombre}** o **{N:Oui / Non}**.",
  "Toca **{N:+ Ajouter une ligne}**, abajo, para cada monstruo u objeto.",
  "Toca una casilla para escribir en ella, y **{N:Terminé}** cuando todo esté relleno.",
 ]),
 ('img', 'tableaux_2.jpg', "Al tocar el nombre de una columna: cambias su nombre y su tipo, o la borras"),
 ('tip', "Toca el nombre de una fila para copiarla, subirla, bajarla o borrarla."),
 ('h2', "Dar sus valores a un monstruo", 'remplir'),
 ('p', "Lo más sencillo: un nodo rellena todas las variables del objeto de una vez."),
 ('ol', [
  "Elige tu monstruo y dale variables de objeto con **los mismos nombres que las columnas**: «life», «attack». Todo está explicado en [Las variables](guide:variables).",
  "Pon el nodo **{N:Remplir depuis le tableau}**: elige el monstruo, la tabla, y escribe el nombre de la fila.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "El monstruo toma la vida y el ataque del Orc: 30 y 6"),
 ('tip', "Las mayúsculas y los acentos no cuentan: la columna «Life» rellena la variable «life»."),
 ('h2', "Un monstruo al azar", 'hasard'),
 ('p', "En lugar del nombre, la fila acepta un número: 1 es la primera. Toca el rombo verde de **{N:Ligne}** y conecta **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Con 3 filas en la tabla: un número del 1 al 3"),
 ('h2', "Leer una sola casilla", 'lire'),
 ('p', "El nodo verde **{N:Case du tableau}** da una casilla: escribe la fila y la columna. Se conecta a cualquier casilla de otro nodo."),
 ('img', 'tableaux/{langue}/lire.png', "La variable «price» toma el precio de la espada: 50"),
 ('h2', "Mostrar toda la tabla: una tienda", 'liste'),
 ('p', "El nodo **{N:Pour chaque ligne}** repite lo mismo para cada fila. Necesitas la tabla «Shop» (Name, price) y un objeto {N:Texte} llamado «row», puesto fuera de la pantalla: es el modelo."),
 ('img', 'tableaux_3.jpg', "El resultado en el juego: una línea de texto por artículo"),
 ('img', 'tableaux/{langue}/boutique.png', "La receta completa"),
 ('ol', [
  "**{N:Pour chaque ligne}**: la salida de arriba se lanza una vez por artículo.",
  "**{N:Créer une copie à}**: una copia del texto. **{N:Numéro en cours}** × -1 la pone 1 metro más abajo cada vez.",
  "**{N:Modifier le texte}** de **{N:L'objet concerné}** (la copia): **{N:Élément en cours}** da el nombre de la fila, «Sword».",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** añade su precio.",
 ]),
 ('tip', "Añade un artículo a la tabla: aparece en la tienda sin tocar los nodos."),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**El monstruo guarda sus valores antiguos**: la variable no tiene el mismo nombre que la columna, o es una variable del juego. Hace falta una variable **del objeto**.",
  "**No pasa nada, o está vacío**: el nombre de la fila no está escrito como en la tabla. Cuidado con los espacios.",
  "**Todas las líneas están en el mismo sitio**: conecta el cálculo a **Y**, no a X.",
  "**Quiero cambiar una casilla durante el juego**: una tabla no cambia durante la partida. Copia el valor en una variable y cambia la variable.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre «El bestiario»: cinco monstruos salen de una tabla, con su color, su tamaño y su grito. Lee también [Las variables](guide:variables)."),
]
