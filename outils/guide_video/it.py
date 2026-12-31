"""Guide « video » (YopNext), langue : it. Mise en forme : voir outils/generer_site.py."""
TITRE = "Mettere un video nel proprio gioco con YopNext"
MENU = "Il video"
SOUS_TITRE = "Guida · con immagini"
DESCRIPTION = "Un'intro, una scena filmata o lo schermo di una TV: importare un video in YopNext, metterlo nella scena e comandarlo con i nodi."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Per YopNext, dalla versione 304. Le schermate sono in francese."
PIED = "YopNext · Il video"
BLOCS = [
 ('h2', "A cosa serve", 'but'),
 ('p', "Un'intro prima del menu, una scena di film tra due livelli, una TV in uno sfondo: metti il video in una scena 2D come un'immagine, e i nodi lo comandano."),
 ('h2', "Importare e mettere il video", 'importer'),
 ('ol', [
  "Tocca **{N:Outils}** → **{N:Assets...}**, poi la cartella **{N:Vidéos}**.",
  "Tocca **{N:Importer...}** e scegli il tuo file: MP4 o WebM, 50 MB al massimo.",
  "Tocca il video, poi **{N:Placer}**: arriva nella scena 2D aperta. Ingrandiscilo con le sue maniglie.",
 ]),
 ('h2', "Le impostazioni", 'regler'),
 ('img', 'video_1.jpg', "In {N:Réglages}, parte {N:Apparence}: le impostazioni del video"),
 ('ul', [
  "**{N:Vidéo}**: il file da riprodurre.",
  "**{N:Jouer au démarrage}**: {N:Oui} = parte da solo quando inizia la scena. {N:Non} = aspetta un nodo.",
  "**{N:En boucle}**: ricomincia senza fine. Va bene per una TV o uno sfondo animato.",
  "**{N:Volume (%)}**: 0 = senza suono.",
 ]),
 ('tip', "Nell'editor vedi uno schermo scuro con ▶: è normale, il video si vede solo nel gioco. Mantiene la sua forma: se l'oggetto ne ha un'altra, ci sono delle bande nere."),
 ('h2', "Un'intro, poi il gioco", 'intro'),
 ('p', "Fai una scena con solo il video, abbastanza grande da riempire il riquadro giallo. Lascia **{N:Jouer au démarrage}** su {N:Oui} e **{N:En boucle}** su {N:Non}. Alla fine, si cambia scena:"),
 ('img', 'video/{langue}/intro.png', "Quando il video è finito, il gioco comincia"),
 ('p', "Pensa a chi l'ha già vista: aggiungi un piccolo pulsante «Salta»."),
 ('img', 'video/{langue}/passer.png', "Un pulsante per saltare l'intro"),
 ('img', 'video_2.jpg', "Nel gioco: il video riempie lo schermo"),
 ('h2', "Comandare il video con i nodi", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Un pulsante per riprodurre, uno per la pausa"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était}, oppure {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: l'immagine resta, il suono tace.",
  "**{N:Arrêter la vidéo}**: pausa e ritorno all'inizio.",
  "**{N:Quand la vidéo est finie}**: avvia il seguito. Un video a ripetizione non finisce mai.",
 ]),
 ('h2', "Buono a sapersi", 'savoir'),
 ('ul', [
  "Il video va in una scena 2D. Per mostrarlo durante un gioco 3D, mettilo in un [HUD](guide:interface#hud).",
  "Funziona su Android e in un gioco web. **Su PC (Windows) non si vede ancora.**",
  "Quattro video possono andare insieme, non di più.",
  "Un video aggiunge tutto il suo peso al tuo gioco. 1280 × 720 basta e avanza.",
 ]),
 ('h2', "Se non funziona", 'souci'),
 ('ul', [
  "**Lo schermo resta nero**: il dispositivo non sa leggere quel file. Convertilo in MP4 (H.264), a 1280 × 720.",
  "**Il file è rifiutato**: supera i 50 MB, o non è né MP4 né WebM. Un .mov o un .avi va convertito.",
  "**Niente suono in un gioco web**: il browser aspetta che il giocatore tocchi lo schermo una prima volta.",
  "**Alla fine non succede niente**: **{N:En boucle}** è su {N:Oui}.",
 ]),
 ('h2', "Per andare oltre", 'plus'),
 ('p', "In **{N:Exemples}**, apri «Prova video»: quattro pulsanti mostrano ogni nodo. Leggi anche [La modalità Novel](guide:novel) per raccontare una storia tra due video."),
]
