"""Guide « Le pantin physique » (YopNext), langue es. Mise en forme : voir outils/generer_site.py."""
TITRE = "El títere físico"
MENU = "Títere físico"
SOUS_TITRE = "Guía · con capturas"
DESCRIPTION = "Unir imágenes entre sí en YopNext para hacer un buggy, una grúa, un puente o un muñeco de trapo: ruedas, muelles, cuerdas, motores, prueba con el dedo y nodos."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para YopNext, a partir de la versión 302."
PIED = "YopNext · Títere físico"
BLOCS = [
 ('h2', "Para qué sirve", 'but'),
 ('p', "Un títere físico está hecho de varias imágenes unidas entre sí. Caen, ruedan y se balancean de verdad. Puedes hacer un buggy, una grúa, un puente, un muñeco de trapo... Es para las escenas 2D."),
 ('img', 'pantin_1.jpg', "La herramienta Títere: las piezas a la izquierda, las uniones abajo, los ajustes a la derecha"),
 ('tip', "Para un personaje que animas tú (caminar, saludar), elige mejor **{N:Animé}**."),
 ('h2', "1. Añadir las piezas", 'pieces'),
 ('ol', [
  "Toca **{N:Outils}** y luego **{N:Pantin...}** Arriba a la izquierda, elige **{N:Physique}**.",
  "Toca **{N:Ajouter des morceaux}** y elige tus imágenes, o trae otras de tu dispositivo con **{N:Importer...}** Hace falta una imagen por pieza: chasis, rueda, cabeza...",
  "Arrastra las piezas para montarlas. Dos piezas que se tocan deben solaparse un poco.",
 ]),
 ('tip', "¿Solo tienes una imagen? **{N:Découper un personnage}** la corta en trozos."),
 ('h2', "2. Unir las piezas", 'liaisons'),
 ('p', "Abre la pestaña **{N:Physique}**. Toca una unión abajo y luego el lugar donde dos piezas se solapan. Para el muelle, la cuerda y la polea, desliza el dedo de una pieza a la otra."),
 ('img', 'pantin/{langue}/liaisons.jpg', "El ejemplo «Todas las uniones»: una unión por casilla"),
 ('table', ["Unión", "Qué hace", "Para hacer"], [
  ["{N:Charnière}", "La pieza gira alrededor de un punto.", "Un brazo, una puerta"],
  ["{N:Soudure}", "Las dos piezas quedan pegadas. Con **{N:Souple}**, se balancean un poco.", "Una cabeza sobre su cuello"],
  ["{N:Ressort}", "Se estira, se encoge y vuelve.", "Un amortiguador"],
  ["{N:Corde}", "Retiene la pieza sin empujarla.", "Una bola de demolición, un farol"],
  ["{N:Roue}", "La pieza rueda, con suspensión y motor.", "Un coche"],
  ["{N:Glissière}", "La pieza se desliza a lo largo de una línea.", "Un ascensor, un pistón"],
  ["{N:Poulie}", "Cuando una pieza sube, la otra baja.", "Un contrapeso"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** une solo las piezas que se solapan. Una pieza redonda se convierte en rueda."),
 ('h2', "3. Ajustar", 'regler'),
 ('p', "Toca el círculo de una unión, o una pieza: sus ajustes aparecen a la derecha."),
 ('ul', [
  "**{N:Moteur}**: la rueda o la bisagra gira sola. Una bisagra también puede apuntar a un ángulo, como el brazo de una grúa.",
  "**{N:Raideur}** y **{N:Amortissement (%)}**: cuanto más rígido, menos se aplasta; cuanto más amortiguado, antes deja de rebotar.",
  "**{N:Peut casser}**: la unión se suelta si el golpe es demasiado fuerte.",
  "**{N:Fixe}**: la pieza ya no se mueve, las demás se mueven a su alrededor.",
  "**{N:Poids}**, **{N:Rebond (%)}** y **{N:Frottement}** se ajustan en cada pieza. Con más rozamiento, una rueda se agarra mejor a la carretera.",
  "**{N:Se prend au doigt}**: este ajuste se ve cuando no hay nada elegido. En **{N:Oui}**, el jugador agarra las piezas durante el juego, incluso varias a la vez.",
 ]),
 ('img', 'pantin_2.jpg', "El motor de la rueda delantera: su velocidad y su fuerza"),
 ('h2', "4. Probar y colocar", 'essayer'),
 ('ol', [
  "Toca **{N:Essayer}**. Agarra una pieza con el dedo y tira. **{N:Ralenti}** muestra bien lo que pasa, **{N:Secouer}** comprueba que todo aguanta.",
  "Toca **{N:Arrêter}**, corrige si hace falta y luego toca **{N:Enregistrer}**.",
  "Toca **{N:Poser dans la scène}**. También hace falta un suelo: un objeto cuyo comportamiento sea **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Durante la prueba, el buggy rueda por un suelo con baches"),
 ('h2', "5. Controlarlo con nodos", 'noeuds'),
 ('p', "Hay cuatro nodos hechos para él. Están en la familia **{N:Physique}**, en **{N:Pantin physique}**. En **{N:Pièce (vide : toutes)}**, escribe el nombre de una pieza, o déjalo vacío para todas."),
 ('img', 'pantin/{langue}/rouler.png', "El buggy avanza mientras se mantiene pulsado el botón derecho"),
 ('ul', [
  "**{N:Moteur du pantin}**: la velocidad, en vueltas por segundo. Un número negativo hace retroceder, 0 apaga el motor. Si la bisagra apunta a un ángulo, escribe ese ángulo.",
  "**{N:Casser une liaison (pantin)}**: la pieza se suelta.",
  "**{N:Changer une pièce (pantin)}**: mostrar, ocultar, agrandar una pieza o hacerla más pesada.",
  "**{N:Régler une liaison (pantin)}**: cambiar la rigidez, la amortiguación o la fuerza del motor.",
 ]),
 ('tip', "En la herramienta, el motor debe estar en **{N:Oui}**; si no, **{N:Moteur du pantin}** no hace nada. Pon su velocidad a 0 para que el buggy espere al jugador."),
 ('h2', "Si no funciona", 'souci'),
 ('ul', [
  "**La unión no se coloca**: toca un lugar donde dos piezas se solapan.",
  "**Una pieza se cae sola**: ninguna unión la sujeta.",
  "**Todo cae al vacío**: el suelo no es **{N:Solide (ne bouge pas)}**.",
  "**El coche no avanza**: sube **{N:Force du moteur}**, o el rozamiento de las ruedas.",
  "**Faltan piezas**: un títere físico tiene 24 como máximo.",
 ]),
 ('h2', "Para ir más lejos", 'plus'),
 ('p', "En **{N:Exemples}**, abre «Todas las uniones» para agarrarlo todo con el dedo, y «El taller del buggy» para ver un juego completo. Para atar dos objetos normales, también está el nodo **{N:Relier}**."),
]
