TITRE = 'Hacer una carrera 3D con rivales en YopNext'
MENU = 'Hacer una carrera (3D)'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'Un circuito, rivales que conducen solos, el puesto, las vueltas y la meta: una carrera 3D completa en YopNext, con unos pocos nodos.'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 318. Las capturas están en francés.'
PIED = 'YopNext · Hacer una carrera (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Necesitas un vehículo para conducir: [un coche](guide:voiture) o [una moto voladora](guide:vaisseau). Esta guía añade la carrera.'),
 ('img', 'course_1.jpg', 'El puesto, la vuelta, el minimapa y el velocímetro de «Motos del desierto»'),

 ('h2', '1. El circuito', 'circuit'),
 ('ol', [
  'Coloca objetos pequeños, por ejemplo **{N:Plaque}**, en el centro de la pista: uno cada 15 metros más o menos, y uno más en las curvas.',
  'Dales a todos el mismo tag, por ejemplo `track`.',
  'Desmarca **{N:Visible}**: el jugador no los verá, pero el circuito funciona igual.',
 ]),
 ('att', 'Colócalos **en el orden de la carrera**: lo que cuenta es el orden de la lista **{N:Objets de la scène}**. El primero es la línea de salida, y hacen falta al menos 3.'),

 ('h2', '2. Los rivales', 'adversaires'),
 ('p', 'Añade otro coche u otra moto, y luego estos dos nodos:'),
 ('img', 'course/{langue}/rivale.png', 'El rival da vueltas al circuito una y otra vez'),
 ('ul', [
  '**Conduce de verdad**: frena antes de las curvas, sigue los baches y vuelve a la pista si se queda atascado.',
  '**{N:Vitesse}** está en metros por segundo: 22 = unos 80 km/h. ¿Demasiado fuerte para el jugador? Baja este número.',
  'Varios rivales: un nodo **{N:Suivre le parcours}** para cada uno, con una velocidad algo distinta.',
 ]),

 ('h2', '3. El puesto y la vuelta', 'place'),
 ('p', 'El nodo verde **{N:Course (3D)}** lo sabe todo de la carrera. Aquí, la variable `position` sigue el puesto del jugador. Muéstrala con un texto: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'El puesto del jugador, 5 veces por segundo'),
 ('ul', [
  '**{N:Sa place}**: 1 = va primero.',
  '**{N:Son tour}**: la vuelta actual, 1 en la salida.',
  '**{N:Ses tours finis}**: 0 en la salida.',
  '**{N:Combien de concurrents}**: el jugador también cuenta.',
  '**{N:Distance à la piste (m)}**: para saber si se ha salido.',
 ]),
 ('tip', 'Atajar no sirve de nada: hay que pasar por todas las etapas. En tu escena HUD, añade también **{N:Mini-carte}** y **{N:Compteur de vitesse}**.'),

 ('h2', '4. La meta', 'arrivee'),
 ('p', 'El evento **{N:Quand un tour est fini}** salta cada vez que se cruza la línea. Después de 3 vueltas, la carrera termina:'),
 ('img', 'course/{langue}/arrivee.png', 'Después de 3 vueltas: un mensaje, y la moto se para'),
 ('p', 'Para saber si ha ganado, mira **{N:Sa place}** en ese momento.'),

 ('h2', '5. El jugador se sale de la pista', 'piste'),
 ('p', 'Cada segundo miramos si está lejos. A más de 20 metros, lo devolvemos al circuito:'),
 ('img', 'course/{langue}/piste.png', '¿Perdido en el desierto? De vuelta a la pista'),

 ('h2', 'Si no funciona', 'souci'),
 ('ul', [
  '**El puesto se queda en 0**: hace falta al menos un rival con **{N:Suivre le parcours}**, en **{N:Course (en boucle)}** o **{N:Course avec dépassements (en boucle)}**.',
  '**Los rivales van a cualquier parte**: las etapas no están en orden. Mira la lista **{N:Objets de la scène}**.',
  '**Un rival corta una curva**: añade una etapa en medio de la curva.',
 ]),

 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'En **{N:Exemples}**, abre «Motos del desierto»: 3 vueltas contra 3 rivales, una cuenta atrás, turbos y sus propios botones. Todo está hecho con nodos. Lee también [Cámara de una escena 3D](guide:camera-3d) y [Motor, polvo y marcas](guide:objet#moteur).'),
]
