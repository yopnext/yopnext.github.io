"""Guide « Zone à plusieurs points » (YopNext), langue es. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Dibujar una zona de varios puntos'
MENU = 'Zona de varios puntos'
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = 'En YopNext, dibuja con el dedo un muro invisible, la orilla de un lago o el borde de tu nivel: prohibido entrar, prohibido salir o simple detección. Y un botón muestra todo lo que bloquea en la escena.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 307."
PIED = 'YopNext · Zona de varios puntos'
BLOCS = [
 ('h2', 'Para qué sirve', 'but'),
 ('p', 'Un muro invisible, la orilla de un lago, un acantilado, el borde de todo tu nivel: la **zona de varios puntos** se dibuja con el dedo, directamente en la escena, con la forma que quieras. Es invisible durante el juego.'),
 ('h2', '1. Dibujar la zona', 'dessiner'),
 ('ol', ['En una escena 2D, toca **{N:+ Ajouter...}** y luego **{N:Zone à plusieurs points}**.', 'Aparece un rectángulo de 4 puntos en el centro de la pantalla: arrastra sus puntos para darle tu forma.', '¿Prefieres empezar de cero? Toca **{N:Tout effacer}** y luego la escena: cada toque pone un punto, y tocar el primer punto cierra el contorno.']),
 ('img', 'zone_points_0.jpg', 'La zona llega como rectángulo: solo falta mover sus puntos'),
 ('tip', 'Con dos dedos mueves la vista sin poner ningún punto.'),
 ('h2', '2. Elegir lo que hace', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (rojo): nadie puede entrar. Para un muro, una roca, un lago.", '**{N:Interdit de sortir}** (azul): lo que está dentro ya no puede salir. Para el borde de un nivel o de una arena.', '**{N:Ne bloque pas}** (verde): se atraviesa, pero sabe cuándo la tocan.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: la sombra está del lado al que no se puede ir'),
 ('h2', '3. Cambiar la forma', 'changer'),
 ('ul', ['Arrastra un punto para moverlo.', 'Arrastra un pequeño **+** para añadir un punto ahí.', 'Toca un punto (se vuelve blanco) y luego **{N:Enlever le point}**.', '¿Un error? Las flechas **↶** y **↷**, arriba de la pantalla.', '**{N:Fini}** guarda la zona. Para volver: tócala y luego **{N:Modifier les points...}** en la ventana **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', 'Los pequeños + añaden un punto; el punto blanco es el que se acaba de tocar'),
 ('att', 'Si el contorno se cruza, YopNext te avisa en naranja: mientras se cruce, la zona no bloquea nada.'),
 ('h2', '4. Reaccionar cuando la tocan', 'noeuds'),
 ('p', 'El nodo **{N:Quand se touchent}** funciona con los tres tipos: elige tu héroe y la zona. Con **{N:Interdit de sortir}**, se activa cuando el héroe llega al borde.'),
 ('h2', '5. Ver lo que bloquea', 'voir'),
 ('p', '¿Tu héroe se detiene sin motivo? En la barra de arriba, toca el botón del pequeño muro de ladrillos: todo lo que detiene a los personajes queda rodeado de rojo, incluso lo invisible o transparente. Tócalo otra vez para apagarlo.'),
 ('img', 'zone_points_4.jpg', 'En rojo: todo lo que es sólido en la escena'),
 ('h2', 'Conviene saber', 'savoir'),
 ('ul', ['La zona es un objeto de la lista: puedes moverla, agrandarla, girarla, duplicarla.', 'Para elegirla con el dedo, toca su dibujo: el interior, o el borde para **{N:Interdit de sortir}**.', 'Solo en las escenas 2D.']),
 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'Para la forma de una sola imagen, ajusta mejor su [zona de contacto](guide:zone). Las formas de moverse: [el comportamiento](guide:comportement).'),
]
