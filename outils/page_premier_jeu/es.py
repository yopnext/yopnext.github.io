"""Page pour débutants « Créer un jeu Android sans programmer », langue : es (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Crear un juego para Android sin programar: tu primer juego, paso a paso"
MENU = "Crea tu primer juego Android"
SOUS_TITRE = "Tutorial para principiantes · no hace falta saber nada · gratis"
DESCRIPTION = "Crea un pequeño juego Android de verdad sin escribir código, en tu tableta o teléfono: un héroe que corre y salta, monedas, una puntuación y tu propio APK."
DEPUIS = "Usamos **YopNext**, un motor de juegos gratuito que se instala en Android (versión 8 o posterior) o en un PC con Windows. [Descargar YopNext](accueil:essai)"
PIED = "YopNext · Crea tu primer juego"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "El juego que vas a crear: un duende corre, salta y atrapa 3 monedas"),
 ("p", "Sí, se puede crear un juego para Android **sin saber programar** e incluso **sin ordenador**. En YopNext colocas objetos en una escena y luego conectas pequeñas tarjetas, los **nodos**, para decir qué ocurre: «cuando el duende toca una moneda, la moneda desaparece»."),
 ("p", "Al final de esta página tendrás un pequeño juego completo, que podrás instalar en tu teléfono y dar a tus amigos."),

 ("h2", "1. Crear el proyecto", "projet"),
 ("ol", [
  "Instala YopNext con el [botón de descarga](accueil:essai) y ábrelo.",
  "Toca **{N:+ Créer un projet...}** y escribe el nombre de tu juego.",
  "Deja **2D** y **{N:Paysage (couché)}**, y toca **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Un proyecto nuevo en 2D"),
 ("p", "El **marco amarillo** muestra lo que verá el jugador. Tu trabajo se guarda solo."),

 ("h2", "2. Poner el suelo", "sol"),
 ("ol", [
  "Toca **{N:+ Ajouter...}**, luego **{N:Formes de base}**, **{N:Carré}** y **{N:Ajouter}**.",
  "A la derecha, en **{N:Réglages}**, toca la pequeña **cadena** junto a **{N:Largeur, hauteur}** para apagarla: así el ancho y el alto se ajustan por separado.",
  "Escribe estos números: X = `0`, Y = `-4`, ancho = `16`, alto = `1`.",
  "Baja un poco en **{N:Réglages}**, toca **{N:Couleur}** y elige un verde.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "El suelo ocupa la parte de abajo del marco amarillo"),
 ("tip", "Un cuadrado ya viene como **{N:Solide (ne bouge pas)}**: el héroe podrá caminar encima. Las distancias están en metros, y el punto 0, 0 está en el centro del marco."),

 ("h2", "3. Añadir el héroe", "heros"),
 ("ol", [
  "Toca **{N:+ Ajouter...}**, luego **{N:Formes de base}**, **{N:Image}** y **{N:Ajouter}**. Se abre una banda abajo.",
  "En el menú de la banda, elige **{N:Images fournies}**, toca **{N:Lutin}** y cierra la banda con la cruz.",
  "Colócalo: X = `-5`, Y = `-2.9`.",
  "Baja en **{N:Réglages}** hasta **{N:Comportement}**. Toca **{N:Tombe (gravité)}** y elige **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Una sola elección, y el duende sabe correr y saltar"),
 ("p", "Toca **{N:▶  Jouer}**, arriba a la derecha. Los botones **<**, **>** y **{N:Saut}** ya están ahí: ¡tu duende corre y salta! Toca **{N:Arrêter}** para volver."),
 ("tip", "¿Tienes tus propios dibujos? Elige **{N:Mes images}** en el mismo menú."),

 ("h2", "4. Añadir tres monedas", "pieces"),
 ("ol", [
  "Añade una **{N:Pièce}**, igual que hiciste con el duende.",
  "En la casilla **{N:Tag}**, arriba del todo en **{N:Réglages}**, escribe `coin`. Una etiqueta le dice al juego que este objeto es una moneda.",
  "Pon su ancho en `1` y colócala: X = `-1`, Y = `-2`.",
  "Toca **{N:Dupliquer}**: la copia ya tiene la misma etiqueta. Colócala: X = `2`, Y = `-1.5`. Habrá que saltar para cogerla.",
  "Toca **{N:Dupliquer}** otra vez: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "Las tres monedas llevan la misma etiqueta: coin (la tercera queda oculta por la ventana, a la derecha)"),

 ("h2", "5. Mostrar la puntuación", "score"),
 ("p", "La puntuación es un número que el juego debe recordar. Se guarda en una **variable**: una caja con un nombre."),
 ("ol", [
  "A la izquierda, toca **{N:Variables...}** y luego **{N:+ Variable}**.",
  "Escribe el nombre `score`, no cambies nada más y toca **{N:Valider}**. Cierra la ventana.",
  "Toca **{N:+ Ajouter...}**, luego **{N:Textes}**, **{N:Texte}** y **{N:Ajouter}**. Colócalo arriba: X = `0`, Y = `3.5`.",
  "En la casilla **{N:Le texte}**, escribe `Puntos: {score}`.",
 ]),
 ("tip", "Durante el juego, `{score}` se sustituye solo por el número. No olvides las llaves { }."),

 ("h2", "6. Recoger las monedas con 3 nodos", "noeuds"),
 ("p", "Aquí es donde otros escribirían código. Tú conectas tres tarjetas. Toca **{N:Nœuds}**, arriba."),
 ("img", "premier_jeu/{langue}/5.jpg", "«Cuando el duende toca una moneda, destruir la moneda y sumar 1 a la puntuación»"),
 ("ol", [
  "Toca el **+** grande y luego **{N:Quand touche un tag}** en **{N:Événements}**. En la tarjeta, elige **{N:Lutin}**; toca la casilla **{N:Tag}**, luego **coin** en la lista, y cierra con la cruz.",
  "Pon el dedo en la flechita a la derecha de la tarjeta, tira del cable hacia la derecha y suéltalo en un lugar vacío. Se abre el menú: elige **{N:Objets}** y luego **{N:Détruire}**. ¡Las dos tarjetas ya están conectadas!",
  "En **{N:Détruire}**, elige **{N:L'objet concerné}**: es la moneda que se acaba de tocar.",
  "Tira de un cable desde **{N:Détruire}**: **{N:Variables}** y luego **{N:Ajouter à variable}**. Ya suma 1 a **score**.",
 ]),
 ("p", "Toca **{N:▶  Jouer}**: las monedas desaparecen y la puntuación sube."),

 ("h2", "7. Mostrar «¡Ganaste!»", "gagne"),
 ("ol", [
  "Tira de un cable desde **{N:Ajouter à variable}**: **{N:Conditions}** y luego **{N:Si variable}**.",
  "Deja **score** y **{N:est au moins}**, y cambia `0` por `3`.",
  "Tira de un cable desde la salida **{N:oui}**: **{N:Affichage et sons}** y luego **{N:Afficher}**. Escribe `¡Ganaste!` en la casilla.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Si la puntuación es al menos 3, mostrar «¡Ganaste!»"),

 ("h2", "8. Poner un cielo azul", "ciel"),
 ("p", "Vuelve a **{N:Scène}**, toca **{N:Réglages de la scène...}**, la pestaña **{N:Ambiance}** y **{N:Changer}** junto a **{N:Fond pendant le jeu}**. Elige un azul."),
 ("img", "premier_jeu/{langue}/8.jpg", "Tres monedas: ¡has ganado!"),

 ("h2", "9. Crear el APK de tu juego", "apk"),
 ("p", "Un **APK** es el archivo que instala un juego en Android. YopNext lo fabrica directamente en tu tableta o teléfono, sin ordenador."),
 ("ol", [
  "Toca **{N:Projet}** y luego **{N:Publier le jeu (APK, page web)...}**",
  "Comprueba el nombre del juego y toca **{N:Exporter le jeu en APK (Android)}**. Elige dónde guardar el archivo.",
  "Abre el archivo para instalar tu juego. Android pide un permiso: es normal en un juego que no viene de Play Store.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "Un APK para Android, o una página web que se abre en cualquier parte"),
 ("tip", "¿Trabajas en PC? El APK se hace desde un dispositivo Android: [pasa tu proyecto de uno a otro](guide:pc#passer). El PC puede crear un juego para Windows (.exe) o una página web."),

 ("h2", "Preguntas frecuentes", "questions"),
 ("ul", [
  "**¿De verdad es gratis?** Sí, YopNext se descarga gratis y no contiene publicidad.",
  "**¿Hace falta un ordenador?** No. Todo este tutorial se hace con el dedo, en una tableta o un teléfono.",
  "**¿Se puede hacer un juego en 3D?** Sí, con los mismos nodos: al principio, elige **3D** en lugar de 2D.",
  "**¿Cómo le doy mi juego a un amigo?** Envíale el archivo APK: no necesita YopNext para jugar.",
  "**¿Se puede publicar el juego en Google Play?** No directamente: Google Play pide otro formato, AAB, que YopNext todavía no fabrica. Puedes compartir el APK o la página web.",
 ]),

 ("h2", "¿Y ahora?", "suite"),
 ("ul", [
  "Añade un enemigo, vidas, un segundo nivel o música: cada idea tiene su mini ficha en [Las bases con los nodos](guide:bases).",
  "Pinta un decorado de verdad con el dedo: [Pintar un decorado (2D)](guide:pinceau-2d).",
  "Ajusta la velocidad y el salto del duende: [El comportamiento de un objeto](guide:comportement).",
  "Abre un juego ya hecho y mira cómo funciona: pestaña **{N:Exemples}**, en [la pantalla de inicio](guide:accueil).",
 ]),
]
