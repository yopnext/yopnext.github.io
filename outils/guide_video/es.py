"""Guide « video » (YopNext), langue : es. Mise en forme : voir outils/generer_site.py."""
TITRE = "Poner un vídeo en tu juego con YopNext"
MENU = "El vídeo"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Una intro, una cinemática o una pantalla de tele: importar un vídeo en YopNext, ponerlo en la escena y controlarlo con los nodos."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 304. Las capturas están en francés."
PIED = "YopNext · El vídeo"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Una intro antes del menú, una escena de película entre dos niveles, una tele en un decorado: pones el vídeo en una escena 2D como una imagen, y los nodos lo controlan."),
 ('h2', "Importar y colocar el vídeo", 'importer'),
 ('ol', [
  "Toca **{N:Outils}** → **{N:Assets...}** y luego la carpeta **{N:Vidéos}**.",
  "Toca **{N:Importer...}** y elige tu archivo: MP4 o WebM, 50 MB como máximo.",
  "Toca el vídeo y luego **{N:Placer}**: llega a la escena 2D abierta. Agrándalo con sus tiradores.",
 ]),
 ('h2', "Los ajustes", 'regler'),
 ('img', 'video_1.jpg', "En {N:Réglages}, parte {N:Apparence}: los ajustes del vídeo"),
 ('ul', [
  "**{N:Vidéo}**: el archivo que se reproduce.",
  "**{N:Jouer au démarrage}**: {N:Oui} = empieza solo cuando comienza la escena. {N:Non} = espera a un nodo.",
  "**{N:En boucle}**: vuelve a empezar sin fin. Va bien para una tele o un fondo animado.",
  "**{N:Volume (%)}**: 0 = sin sonido.",
 ]),
 ('tip', "En el editor ves una pantalla oscura con ▶: es normal, el vídeo solo se reproduce en el juego. Conserva su forma: si el objeto tiene otra, salen bandas negras."),
 ('h2', "Una intro y luego el juego", 'intro'),
 ('p', "Haz una escena solo con el vídeo, lo bastante grande para llenar el marco amarillo. Deja **{N:Jouer au démarrage}** en {N:Oui} y **{N:En boucle}** en {N:Non}. Al final, cambiamos de escena:"),
 ('img', 'video/{langue}/intro.png', "Cuando el vídeo termina, empieza el juego"),
 ('p', "Piensa en quienes ya lo han visto: añade un botoncito «Saltar»."),
 ('img', 'video/{langue}/passer.png', "Un botón para saltar la intro"),
 ('img', 'video_2.jpg', "En el juego: el vídeo llena la pantalla"),
 ('h2', "Controlar el vídeo con los nodos", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Un botón para reproducir, un botón para la pausa"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était}, o {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: la imagen se queda, el sonido se calla.",
  "**{N:Arrêter la vidéo}**: pausa y vuelta al principio.",
  "**{N:Quand la vidéo est finie}**: lanza lo que sigue. Un vídeo en bucle no termina nunca.",
 ]),
 ('h2', "Bueno es saberlo", 'savoir'),
 ('ul', [
  "El vídeo se pone en una escena 2D. Para mostrarlo durante un juego 3D, ponlo en un [HUD](guide:interface#hud).",
  "Funciona en Android y en un juego web. **En PC (Windows) todavía no se reproduce.**",
  "Pueden reproducirse cuatro vídeos a la vez, no más.",
  "Un vídeo añade todo su peso a tu juego. 1280 × 720 es más que suficiente.",
 ]),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La pantalla se queda negra**: el aparato no sabe leer ese archivo. Conviértelo a MP4 (H.264), en 1280 × 720.",
  "**El archivo es rechazado**: pasa de 50 MB, o no es ni MP4 ni WebM. Un .mov o un .avi hay que convertirlo.",
  "**No hay sonido en un juego web**: el navegador espera a que el jugador toque la pantalla una primera vez.",
  "**No pasa nada al final**: **{N:En boucle}** está en {N:Oui}.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre «Prueba de vídeo»: cuatro botones muestran cada nodo. Lee también [El modo Novel](guide:novel) para contar una historia entre dos vídeos."),
]
