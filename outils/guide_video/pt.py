"""Guide « video » (YopNext), langue : pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "Colocar um vídeo no seu jogo com o YopNext"
MENU = "O vídeo"
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = "Uma intro, uma cinemática ou uma tela de TV: importar um vídeo no YopNext, colocar na cena e comandar com os nós."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 304. As capturas estão em francês."
PIED = "YopNext · O vídeo"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Uma intro antes do menu, uma cena de filme entre duas fases, uma TV em um cenário: você coloca o vídeo em uma cena 2D como uma imagem, e os nós comandam."),
 ('h2', "Importar e colocar o vídeo", 'importer'),
 ('ol', [
  "Toque em **{N:Outils}** → **{N:Assets...}** e depois na pasta **{N:Vidéos}**.",
  "Toque em **{N:Importer...}** e escolha o arquivo: MP4 ou WebM, no máximo 50 MB.",
  "Toque no vídeo e depois em **{N:Placer}**: ele chega na cena 2D aberta. Aumente com as alças.",
 ]),
 ('h2', "Os ajustes", 'regler'),
 ('img', 'video_1.jpg', "Em {N:Réglages}, parte {N:Apparence}: os ajustes do vídeo"),
 ('ul', [
  "**{N:Vidéo}**: o arquivo que toca.",
  "**{N:Jouer au démarrage}**: {N:Oui} = começa sozinho quando a cena começa. {N:Non} = espera um nó.",
  "**{N:En boucle}**: recomeça sem parar. Bom para uma TV ou um fundo animado.",
  "**{N:Volume (%)}**: 0 = sem som.",
 ]),
 ('tip', "No editor, você vê uma tela escura com ▶: é normal, o vídeo só toca no jogo. Ele mantém a forma dele: se o objeto tiver outra, aparecem faixas pretas."),
 ('h2', "Uma intro, depois o jogo", 'intro'),
 ('p', "Faça uma cena só com o vídeo, grande o bastante para encher o quadro amarelo. Deixe **{N:Jouer au démarrage}** em {N:Oui} e **{N:En boucle}** em {N:Non}. No fim, mudamos de cena:"),
 ('img', 'video/{langue}/intro.png', "Quando o vídeo termina, o jogo começa"),
 ('p', "Pense em quem já viu: adicione um botãozinho “Pular”."),
 ('img', 'video/{langue}/passer.png', "Um botão para pular a intro"),
 ('img', 'video_2.jpg', "No jogo: o vídeo enche a tela"),
 ('h2', "Comandar o vídeo com os nós", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Um botão para tocar, um botão para a pausa"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était}, ou {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: a imagem fica, o som para.",
  "**{N:Arrêter la vidéo}**: pausa e volta ao começo.",
  "**{N:Quand la vidéo est finie}**: lança o que vem depois. Um vídeo em repetição nunca termina.",
 ]),
 ('h2', "Bom saber", 'savoir'),
 ('ul', [
  "O vídeo fica em uma cena 2D. Para mostrar durante um jogo 3D, coloque em um [HUD](guide:interface#hud).",
  "Funciona no Android e em um jogo web. **No PC (Windows), ainda não toca.**",
  "Quatro vídeos podem tocar ao mesmo tempo, não mais.",
  "Um vídeo soma todo o peso dele ao seu jogo. 1280 × 720 é mais que suficiente.",
 ]),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A tela fica preta**: o aparelho não sabe ler esse arquivo. Converta para MP4 (H.264), em 1280 × 720.",
  "**O arquivo é recusado**: passa de 50 MB, ou não é MP4 nem WebM. Um .mov ou .avi precisa ser convertido.",
  "**Sem som em um jogo web**: o navegador espera o jogador tocar na tela uma primeira vez.",
  "**Nada acontece no fim**: **{N:En boucle}** está em {N:Oui}.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra “Teste de vídeo”: quatro botões mostram cada nó. Leia também [O modo Novel](guide:novel) para contar uma história entre dois vídeos."),
]
