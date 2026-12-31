"""Guide « terrain » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Crear un paisaje 3D en YopNext"
MENU = "Terreno 3D"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Montañas, ríos, bosques: esculpir, pintar y plantar un paisaje 3D con el dedo en YopNext, y luego caminar por él en el juego."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 304. Las capturas están en francés."
PIED = "YopNext · Terreno 3D"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Con esta herramienta haces el suelo de tu juego 3D con el dedo: montañas, valles, caminos, bosques, lagos. También puedes partir de un paisaje ya hecho y retocarlo."),
 ('h2', "Tu primer paisaje en 1 minuto", 'ouvrir'),
 ('ol', [
  "Abre una escena 3D y luego **{N:Outils}** → **{N:Terrain 3D...}**.",
  "En la pestaña **{N:Relief}**, elige un modelo en la lista de **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** o **{N:Falaises}**.",
  "Toca **{N:Créer}**. Aparece el paisaje, ya con colores.",
 ]),
 ('img', 'terrain_1.jpg', "La pestaña {N:Relief}, con el modelo {N:Montagnes}"),
 ('tip', "Un dedo pinta, dos dedos mueven la vista. El botón **{N:Vue}** permite girar con un solo dedo, **{N:Dessus}** lo muestra todo desde arriba. **↶** deshace el último trazo."),
 ('h2', "Esculpir el suelo", 'relief'),
 ('p', "Elige una herramienta y desliza el dedo por el suelo. Cuanto más insistes, más actúa:"),
 ('ul', [
  "**{N:Monter}** y **{N:Creuser}**: una colina, un hoyo. Los seis círculos amarillos cambian la forma del pincel.",
  "**{N:Aplatir}**: un lugar plano, para poner una casa o una carretera.",
  "**{N:Lisser}**: suaviza las pendientes demasiado fuertes.",
  "**{N:Bosses}**: un suelo irregular, más natural.",
  "**{N:Paliers}**: grandes escalones.",
  "**{N:Taille}** y **{N:Force}**: el ancho del pincel y su potencia.",
 ]),
 ('p', "**{N:Plat}** lo deja todo plano, **{N:Tout lisser}** suaviza todo el paisaje. **{N:Image → relief}** crea el relieve con una imagen gris de tu proyecto: negro = abajo, blanco = arriba."),
 ('tip', "Los objetos puestos en el suelo suben y bajan con él."),
 ('h2', "Pintar el suelo", 'peinture'),
 ('img', 'terrain_2.jpg', "La pestaña {N:Peinture}: un camino de tierra pintado con el dedo"),
 ('p', "Tienes cuatro capas. Toca una capa, elige su imagen debajo (hierba, tierra, roca, arena, nieve...) y pinta."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext pinta solo según la altura y la pendiente. En cuanto pintas a mano, la casilla se desmarca.",
  "**{N:Remplir}**: pone la capa elegida en todas partes.",
  "**Tus propias imágenes**: impórtalas en PNG en los Assets, carpeta **{N:Images}**. Salen después de las de YopNext, con la flecha ▶.",
 ]),
 ('h2', "Plantar árboles y rocas", 'plantes'),
 ('img', 'terrain_3.jpg', "La pestaña {N:Plantes}: abetos, árboles y rocas mezclados"),
 ('ol', [
  "Toca lo que quieres plantar. Puedes elegir varios, YopNext los mezcla.",
  "Toca **{N:Planter}** y desliza el dedo por el suelo. **{N:Densité}** los junta más o menos, **{N:Grandeur}** cambia su tamaño.",
  "Para quitar algunos, toca **{N:Arracher}** y vuelve a pasar por encima.",
 ]),
 ('tip', "Tus modelos 3D importados también están ahí. Hay 2 000 plantas como máximo. Son decorado: el jugador las atraviesa y un nodo no puede elegirlas. Para un árbol que bloquee, pon un objeto de verdad."),
 ('h2', "Añadir agua", 'eau'),
 ('img', 'terrain_4.jpg', "La pestaña {N:Eau}: una isla, una laguna"),
 ('p', "Marca **{N:Eau}**: llena todo lo que está por debajo de su altura. Para un lago, cava un hoyo; para un río, un surco largo."),
 ('ul', [
  "**{N:Hauteur}**: sube o baja el nivel del agua.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: colores ya listos. **{N:Autre...}**: el color que quieras.",
  "**{N:Opacité}** y **{N:Vagues}**: ver el fondo o no, y el movimiento del agua.",
 ]),
 ('h2', "En el juego", 'jeu'),
 ('img', 'terrain_6.jpg', "El paisaje en el juego"),
 ('p', "Cierra la herramienta con la cruz y toca **{N:▶  Jouer}**: el terreno ya es sólido, no hay nada que ajustar."),
 ('ul', [
  "Un **{N:Personnage (joystick, saut)}** camina por las pendientes, un objeto **{N:Tombe (gravité)}** rueda hasta abajo.",
  "Un simple decorado puesto en el suelo también sigue el relieve cuando un nodo lo mueve.",
  "El agua no bloquea ni ahoga. Para reaccionar cuando el jugador entra, pon dentro un {N:Cube} en **{N:Décor (traversable)}**, opacidad 0, y usa el nodo **{N:Quand se touchent}**.",
 ]),
 ('h2', "Guardar y reutilizar un paisaje", 'maps'),
 ('img', 'terrain_5.jpg', "La pestaña {N:Réglages}: nombre del mapa, tamaño del terreno y vistas"),
 ('p', "En **{N:Réglages}**, escribe un nombre y toca **{N:Enregistrer}**: tu paisaje se guarda en los Assets, carpeta **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}**: pone un mapa guardado en la escena abierta. Es una copia: cambiar la escena no cambia el mapa.",
  "**{N:Taille du terrain}**: 100, 200 o 300 m de lado. Cuanto más grande, menos detallado es el relieve.",
  "**{N:Partager}**, en los Assets: envía tu mapa a alguien, que lo abre con **{N:Importer...}**.",
 ]),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La herramienta no se abre**: necesita una escena 3D.",
  "**El juego va lento**: pon menos plantas y desmarca **{N:Ombres des plantes}** en **{N:Réglages}**.",
  "**Un objeto está enterrado o flota**: elígelo y cambia su posición **Y** (la altura).",
  "**Mi dedo mueve la vista en vez de pintar**: el botón **{N:Vue}** está encendido, tócalo.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "Lee también [Construir con la cuadrícula](guide:grille), [Cámara de una escena 3D](guide:camera-3d) y [Hacer un coche](guide:voiture): rueda muy bien por las colinas."),
]
