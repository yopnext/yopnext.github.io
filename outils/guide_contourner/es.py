TITRE = 'Enemigos que rodean las paredes en YopNext'
MENU = 'Enemigos que rodean las paredes (2D)'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'En YopNext, un enemigo encuentra solo el camino hasta el héroe: rodea las paredes y pasa por las puertas abiertas. Con un solo nodo, o sin nodos con una patrulla.'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 320. Las capturas están en francés.'
PIED = 'YopNext · Enemigos que rodean las paredes (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'En una mazmorra o un laberinto visto desde arriba, el enemigo busca solo su camino. No hay casillas ni puntos que colocar: mira tus paredes.'),
 ('img', 'contourner_1.jpg', 'El rojo ha rodeado las paredes para llegar hasta el héroe azul. El gris va recto: se queda pegado'),

 ('h2', 'Con un nodo', 'noeud'),
 ('ol', [
  'Coloca a tu héroe y ponlo en **{N:Personnage vu de dessus}**. Pon tus paredes en **{N:Solide (ne bouge pas)}**.',
  'Coloca al enemigo y ponlo también en **{N:Personnage vu de dessus}**, con **{N:Commandes}** en **{N:Aucune}**.',
  'En los nodos, conecta **{N:Au démarrage}** con **{N:Poursuivre}**: primero el enemigo, luego el héroe.',
  'Toca **{N:▶  Jouer}** y escóndete detrás de una pared: él la rodea.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Bastan dos nodos'),
 ('ul', [
  '**{N:Contourne les murs}** o **{N:Va tout droit}**: un nodo nuevo rodea. En tus proyectos antiguos no cambia nada: va recto hasta que elijas lo otro.',
  "**{N:Sans passage : s'approche}**: si todo está cerrado, se acerca al héroe todo lo posible.",
  '**{N:Sans passage : attend}**: si todo está cerrado, deja de moverse. Vuelve a salir en cuanto se abre un paso.',
 ]),

 ('h2', 'Un guardia que hace su ronda, sin nodos', 'patrouille'),
 ('ol', [
  'Pon al guardia en **{N:Patrouille}** y toca **{N:Réglages...}**.',
  'Pon **{N:Départ vers}** en **{N:Haut}** o **{N:Bas}**: así puede ir en todas las direcciones.',
  'Escribe una distancia en **{N:Poursuit le héros (m)}**, por ejemplo `5`.',
  "Aparecen dos ajustes: **{N:Devant un mur}** (elige **{N:Contourne}**) y **{N:Sans passage}** ({N:S'approche} o {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'La patrulla y sus dos ajustes: {N:Devant un mur} y {N:Sans passage}'),
 ('p', 'Cuando el héroe está demasiado lejos, el guardia vuelve a su sitio rodeando las paredes y sigue con su ronda.'),

 ('h2', 'Qué cuenta como pared', 'murs'),
 ('ul', [
  'Los objetos puestos en **{N:Solide (ne bouge pas)}**, el decorado sólido pintado con el pincel y las [zonas de varios puntos](guide:zone-points) que bloquean.',
  'No es una pared: el **{N:Décor (traversable)}**, ni un objeto con **{N:Capteur (détecte, sans choc)}** marcado.',
  'Una caja puesta en **{N:Tombe (gravité)}** tampoco es una pared: el enemigo la empuja.',
  'El enemigo tiene en cuenta su tamaño: un monstruo grande no cabe por un hueco pequeño.',
 ]),
 ('tip', 'Una puerta que se abre o se cierra durante el juego cambia su camino: él solo busca otro.'),

 ('h2', 'Si no funciona', 'souci'),
 ('ul', [
  '**Se queda pegado a la pared**: mira si el nodo está en **{N:Contourne les murs}**.',
  '**No se mueve**: quizá el paso es demasiado estrecho para él. Haz más pequeño al enemigo o más ancho el pasillo.',
  '**Atraviesa las paredes**: tus paredes están en **{N:Décor (traversable)}**. Ponlas en **{N:Solide (ne bouge pas)}**.',
  '**No veo {N:Devant un mur}**: hace falta **{N:Départ vers}** en **{N:Haut}** o **{N:Bas}**, y una distancia en **{N:Poursuit le héros (m)}**.',
  '**Mi juego se ve de lado, o es en 3D**: ahí el enemigo va siempre recto.',
  '**Mis enemigos se pisan**: rodean las paredes, pero no se esquivan entre ellos.',
 ]),

 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'En **{N:Exemples}**, abre «Los guardias de la mazmorra» y cierra la puerta para verlos cambiar de camino. Lee también [Comportamiento](guide:comportement#patrouille) y [Pintar un decorado](guide:pinceau-2d).'),
]
