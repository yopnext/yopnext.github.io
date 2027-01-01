TITRE = 'Subir a un vehículo y bajar en YopNext'
MENU = 'Subir a un vehículo (3D)'
SOUS_TITRE = 'Guía · con capturas'
DESCRIPTION = 'Tu personaje camina, sube a un coche o a una moto voladora, conduce y vuelve a bajar en YopNext: la casilla que hay que marcar, el conductor visible, los botones y los nodos.'
DEPUIS = 'ℹ️ Para YopNext, a partir de la versión 319. Las capturas están en francés.'
PIED = 'YopNext · Subir a un vehículo (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Sin ningún nodo', 'simple'),
 ('ol', [
  'En una escena 3D, toca **{N:+ Ajouter...}** y añade **{N:Chevalier animé}**, luego **{N:Voiture}** o **{N:Moto volante}**.',
  'Elige el vehículo. En **{N:Réglages}**, parte **{N:Comportement}**, toca **{N:Réglages...}**.',
  'Marca **{N:On peut monter dedans}**.',
  'Toca **{N:▶  Jouer}**. Acerca tu personaje al vehículo: aparece el botón **{N:Monter (véhicule)|Monter}**. Al volante, se convierte en **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Junto al camión: aparece el botón {N:Monter (véhicule)|Monter}'),
 ('p', 'Los botones y la cámara pasan solos del personaje al vehículo. Mientras no hay nadie dentro, espera aparcado, con el motor apagado. En PC: la tecla E.'),

 ('h2', 'Ver al conductor', 'conducteur'),
 ('p', 'El ajuste **{N:Conducteur}** ofrece **{N:Caché}** (el personaje desaparece dentro del vehículo) o **{N:Visible}** (se le ve sentado encima, para una moto o un kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. El caballero va sentado en la moto'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: sube o baja al personaje en su asiento.',
  '**{N:Siège avant (m)}**: lo adelanta, o lo atrasa con un número negativo.',
 ]),
 ('tip', 'Tu personaje se sienta si su modelo 3D tiene una animación cuyo nombre empieza por `Sit`. El caballero incluido tiene una. Si no, se queda de pie.'),

 ('h2', 'Tu propio botón', 'bouton'),
 ('p', "En tu escena HUD, añade un **{N:Bouton d'action}** y elige **{N:Monter / descendre (véhicule)|Monter / descendre}** en **{N:Ce bouton fait}**. Sustituye al botón incluido."),
 ('p', 'Tus otros botones solo se muestran cuando sirven: los pedales al volante, el salto a pie.'),

 ('h2', 'Con nodos', 'noeuds'),
 ('p', 'El nodo **{N:Quand on monte / descend (3D)}** lanza lo que quieras en ese momento: un mensaje, un ruido, una música.'),
 ('img', 'monter/{langue}/monte.png', 'Un mensaje cuando el personaje sube al coche'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: elige el vehículo y luego **{N:On monte}** o **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: hace subir o bajar a un personaje. **{N:L'un ou l'autre}**: baja si está dentro; si no, sube.",
  '**{N:Si est dans un véhicule (3D)}**: dos salidas, sí y no. Ejemplo: el guardia no ataca a un jugador que va en coche.',
 ]),
 ('p', 'Con **{N:Monter (de loin)}**, el personaje sube aunque esté en la otra punta de la escena. Ejemplo: tocar el coche para subir.'),
 ('img', 'monter/{langue}/toucher.png', 'Basta con tocar el coche para subir'),

 ('h2', 'Si no funciona', 'souci'),
 ('ul', [
  '**No hay botón**: acércate más y comprueba que la casilla está marcada.',
  '**Sigue sin haber botón**: tu personaje debe estar en **{N:Personnage (joystick, saut)}**, y sus **{N:Commandes}** no en **{N:Aucune}**.',
  '**El coche se va sin mí**: la casilla **{N:On peut monter dedans}** no está marcada.',
  '**La moto conserva su piloto aparcada**: viene de una versión más antigua. Borra su archivo en **{N:Assets}** y añádela de nuevo.',
  '**Nada de esto en 2D**: los vehículos solo existen en una escena 3D.',
 ]),

 ('h2', 'Para ir más lejos', 'plus'),
 ('p', 'En **{N:Exemples}**, abre «Subir a un vehículo»: un caballero, un camión y una moto voladora. Lee también [Hacer un coche](guide:voiture) y [Hacer una moto voladora](guide:vaisseau).'),
]
