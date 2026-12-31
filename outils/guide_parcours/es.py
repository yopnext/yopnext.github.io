"""Guide « Parcours » (YopNext), langue es. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Dibujar el camino de los enemigos'
MENU = 'Crear un recorrido'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'En YopNext, dibuja con el dedo el camino que siguen los enemigos, un coche o un guardia: curvas, cruces, pausas. El nodo «Seguir el recorrido» hace el resto.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 309.'
PIED = 'YopNext · Crear un recorrido'
BLOCS = [
 ('h2', 'Para qué sirve', 'but'),
 ('p', 'Monstruos que avanzan hacia tu castillo, un guardia que hace su ronda, un tren en sus vías: dibujas un **recorrido** con el dedo en la escena y tus objetos lo siguen solos. Es invisible durante el juego.'),
 ('h2', '1. Dibujar el camino', 'dessiner'),
 ('ol', ['En una escena 2D, toca **{N:+ Ajouter...}** y luego **{N:Créer un parcours}**.', 'Ya hay un camino de 3 puntos. Toca la escena: sigue hasta tu dedo.', 'Arrastra un punto para moverlo, o un pequeño **+** para añadir uno en medio.']),
 ('img', 'parcours_1.jpg', 'El camino llega con 3 puntos: verde la salida, rojo la llegada'),
 ('h2', '2. Hacer un cruce', 'carrefour'),
 ('ol', ['Toca un punto del camino: aparece una **flecha azul** al lado.', 'Tira de esa flecha hacia un sitio vacío: crea una segunda salida. Tira hasta otro punto: se une a él.', 'El punto se vuelve un rombo y la ventana pregunta cómo elegir la salida.']),
 ('ul', ['**{N:Au hasard}**: ajusta la probabilidad de cada salida con − y +.', '**{N:Chacun son tour}**: el primero toma la salida 1, el siguiente la salida 2, y así sucesivamente.', '**{N:Selon une variable}**: la variable vale 1, es la salida 1; vale 2, es la salida 2. Útil para un cambio de vías.']),
 ('img', 'parcours_2.jpg', 'Un cruce con dos salidas: el rombo es el punto elegido'),
 ('h2', '3. Ajustar el camino', 'regler'),
 ('ul', ['**{N:Attendre ici}**: el objeto se para unos segundos en ese punto.', '**{N:Départ ici}**: el camino empieza en ese punto.', '**{N:Enlever le point}**: sus vecinos se unen.', '**{N:Virages arrondis}**: gira con suavidad en vez de golpe.', '**{N:Voir passer}**: unos circulitos recorren el camino, sin lanzar el juego.', '**{N:Fini}** guarda el recorrido. Para volver a él: tócalo y luego **{N:Modifier le parcours...}** en la ventana **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, con giros redondeados'),
 ('h2', '4. Hacer que lo sigan', 'suivre'),
 ('ol', ['En los nodos, añade **{N:Suivre le parcours}** después del evento que quieras.', 'Elige el objeto y luego el recorrido: el primero de la escena ya está elegido.', 'Lanza el juego: el objeto se coloca en la salida y arranca.']),
 ('ul', ['Al final: **{N:Une fois}** se para, **{N:En boucle}** vuelve a empezar, **{N:Aller-retour}** vuelve sobre sus pasos.', 'Con varios: **{N:En file}**, **{N:Chacun sa voie}** uno al lado de otro, o **{N:Ils se dépassent}** cuando uno es más rápido.', 'Su imagen: **{N:Image retournée}** cuando va a la izquierda, o **{N:Image qui tourne}** para un coche visto desde arriba.']),
 ('img', 'parcours_4.jpg', 'El nodo: el objeto, el recorrido, qué hace al final, su velocidad'),
 ('h2', '5. Cuando llega', 'arrivee'),
 ('p', 'El nodo **{N:Quand arrive au bout du chemin}** se activa en cada llegada: quita una vida y luego destruye al enemigo, por ejemplo. Para una oleada de monstruos, crea copias con **{N:Faire apparaître}** y haz que cada copia siga el recorrido.'),
 ('h2', '6. Usarlo en otra escena', 'autre-scene'),
 ('p', '**{N:Fini}** también guarda el recorrido en los archivos del proyecto: **{N:Assets...}**, carpeta **{N:Parcours}**. Allí puedes renombrarlo, duplicarlo o borrarlo.'),
 ('ul', ['Abre la otra escena y luego **{N:Assets...}**, carpeta **{N:Parcours}**: elígelo y toca **{N:Placer}**.', 'Es una **copia**: cambiarla no cambia el recorrido de la primera escena.', '**{N:Modifier}** vuelve a abrir el dibujo si ese recorrido está en la escena abierta.']),
 ('img', 'parcours_5.jpg', 'La carpeta de los recorridos, con un pequeño dibujo de cada camino'),
 ('h2', 'Conviene saber', 'savoir'),
 ('ul', ['Un camino que vuelve a su salida da vueltas sin fin: no tiene llegada.', '**{N:Course (en boucle)}** funciona en un camino que da la vuelta, sin cruces.', 'El recorrido es un objeto de la lista: puedes moverlo, agrandarlo o duplicarlo.', 'Solo en escenas 2D. En 3D, usa **{N:Étapes par tag}**: los objetos con la misma etiqueta sirven de etapas.']),
 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'Para detener a tus personajes: [la zona de varios puntos](guide:zone-points). Otras formas de moverse: [el comportamiento](guide:comportement).'),
]
