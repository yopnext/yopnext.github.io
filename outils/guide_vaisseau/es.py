TITRE = 'Hacer una moto voladora para conducir en YopNext'
MENU = 'Hacer una moto voladora (3D)'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'Una moto voladora o una nave 3D que flota sobre el suelo, sigue las pendientes y se inclina en las curvas en YopNext: mandos, ajustes, turbo y nodos.'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 318. Las capturas están en francés.'
PIED = 'YopNext · Hacer una moto voladora (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'La moto ya preparada', 'prete'),
 ('ol', [
  'En una escena 3D, toca **{N:+ Ajouter...}** y luego **{N:Moto volante}**.',
  'Toca **{N:▶  Jouer}**. Flota **sin ningún nodo**, y la cámara la sigue.',
 ]),
 ('img', 'vaisseau_1.jpg', 'El juego «Motos del desierto», que puedes abrir en {N:Exemples}'),

 ('h2', 'Conducir', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: avanza. **{N:Freiner}**: va más despacio, pero nunca retrocede.',
  '**{N:Reculer}**: un botón aparte, para salir de un atasco.',
  '**<** y **>**: gira y se inclina. Si tu dedo resbala fuera del botón, sigue girando hasta que lo levantes.',
  'En PC: las flechas del teclado.',
 ]),
 ('p', 'Sigue las pendientes sola y nunca vuelca. Un acantilado demasiado empinado la detiene.'),

 ('h2', 'Los ajustes', 'reglages'),
 ('p', 'Elige la moto. En **{N:Réglages}**, parte **{N:Comportement}**, toca **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'La forma de moverse {N:Vaisseau} y sus ajustes'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: la distancia entre el suelo y la moto.',
  '**{N:Penche (°)}**: cuánto se inclina en las curvas. 0 = se queda plana.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** y **{N:Freins}**: cuanto mayor es el número, más corre, arranca o frena.',
  '**{N:Adhérence (%)}**: cuanto menor es el número, más resbala de lado en las curvas.',
 ]),
 ('tip', 'Los **{N:Commandes}** son los mismos que para el coche: botones, joystick o inclinar el dispositivo. Lee [Hacer un coche](guide:voiture#reglages).'),

 ('h2', 'Con tu propio modelo 3D', 'modele'),
 ('p', 'Importa tu modelo y colócalo en la escena. En **{N:Réglages}**, parte **{N:Comportement}**, elige **{N:Vaisseau}**. Sirve para una moto, una nave, una alfombra voladora...'),

 ('h2', 'El turbo', 'turbo'),
 ('p', 'Coloca un objeto en la pista, por ejemplo una flecha, y dale el tag `turbo`. Luego añade estos dos nodos:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'La moto toca una flecha: 45 km/h más durante 1,3 segundos'),
 ('p', 'El nodo **{N:Turbo (véhicule 3D)}** también funciona con un coche. Frenar corta el efecto.'),

 ('h2', 'Controlar la moto con nodos', 'commander'),
 ('p', 'El nodo **{N:Commander le véhicule (3D)}** conduce en lugar del jugador. Ejemplo: la moto espera 3 segundos antes de salir.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Una salida parada, como en una carrera de verdad'),
 ('ul', [
  "**{N:L'arrêter}**: frena y ya no responde. **{N:Laisser conduire}**: el jugador recupera el control.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: para una escena de cine o un piloto propio.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: solo la dirección.',
  '**{N:Remettre sur la piste}**: vuelve al centro del circuito, parada y en el sentido correcto.',
 ]),
 ('att', 'Una orden dura hasta **{N:Laisser conduire}**. Si el jugador ya no puede conducir, falta ese nodo.'),
 ('p', 'Tu personaje también puede subir a la moto y bajar (versión 319): lee [Subir a un vehículo](guide:monter).'),

 ('h2', 'Si no funciona', 'souci'),
 ('ul', [
  '**{N:Vaisseau} no está en la lista**: solo existe en una escena 3D.',
  '**Va hacia atrás cuando acelero**: la parte delantera de tu modelo está en el lado contrario. Dale la vuelta en un programa 3D o usa otro.',
  '**Atraviesa un muro**: pon el muro en **{N:Solide (ne bouge pas)}**.',
  '**El turbo no hace nada**: el tag del objeto y el del nodo deben estar escritos igual.',
 ]),

 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'Añade rivales: [Hacer una carrera](guide:course). Dibuja tus propios botones y pégalos a los bordes de la pantalla: [Botones e interfaz](guide:interface#hud). Dibuja el desierto: [Terreno 3D](guide:terrain).'),
]
