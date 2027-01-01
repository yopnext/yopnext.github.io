"""Page pour débutants « Créer un jeu Android sans programmer », langue : pt (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Criar um jogo para Android sem programar: seu primeiro jogo, passo a passo"
MENU = "Crie seu primeiro jogo Android"
SOUS_TITRE = "Tutorial para iniciantes · não precisa saber nada · grátis"
DESCRIPTION = "Crie um joguinho Android de verdade sem escrever código, no tablet ou no celular: um herói que corre e pula, moedas, uma pontuação e depois o seu APK."
DEPUIS = "Usamos o **YopNext**, um motor de jogos gratuito que se instala no Android (versão 8 ou mais recente) ou em um PC com Windows. [Baixar o YopNext](accueil:essai)"
PIED = "YopNext · Crie seu primeiro jogo"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "O jogo que você vai criar: um duende corre, pula e pega 3 moedas"),
 ("p", "Sim, dá para criar um jogo Android **sem saber programar** e até **sem computador**. No YopNext, você coloca objetos em uma cena e depois liga pequenos cartões, os **nós**, para dizer o que acontece: \"quando o duende toca em uma moeda, a moeda desaparece\"."),
 ("p", "No fim desta página, você terá um joguinho completo, que poderá instalar no celular e dar aos seus amigos."),

 ("h2", "1. Criar o projeto", "projet"),
 ("ol", [
  "Instale o YopNext com o [botão de download](accueil:essai) e abra-o.",
  "Toque em **{N:+ Créer un projet...}** e escreva o nome do seu jogo.",
  "Deixe **2D** e **{N:Paysage (couché)}** e toque em **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Um novo projeto em 2D"),
 ("p", "A **moldura amarela** mostra o que o jogador vai ver. Seu trabalho é salvo sozinho."),

 ("h2", "2. Colocar o chão", "sol"),
 ("ol", [
  "Toque em **{N:+ Ajouter...}**, depois em **{N:Formes de base}**, **{N:Carré}** e **{N:Ajouter}**.",
  "À direita, em **{N:Réglages}**, toque na pequena **corrente** ao lado de **{N:Largeur, hauteur}** para desligá-la: assim a largura e a altura são ajustadas separadamente.",
  "Escreva estes números: X = `0`, Y = `-4`, largura = `16`, altura = `1`.",
  "Desça um pouco em **{N:Réglages}**, toque em **{N:Couleur}** e escolha um verde.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "O chão ocupa a parte de baixo da moldura amarela"),
 ("tip", "Um quadrado já vem como **{N:Solide (ne bouge pas)}**: o herói vai poder andar em cima. As distâncias são em metros, e o ponto 0, 0 fica no meio da moldura."),

 ("h2", "3. Adicionar o herói", "heros"),
 ("ol", [
  "Toque em **{N:+ Ajouter...}**, depois em **{N:Formes de base}**, **{N:Image}** e **{N:Ajouter}**. Uma faixa se abre embaixo.",
  "No menu da faixa, escolha **{N:Images fournies}**, toque em **{N:Lutin}** e feche a faixa com o X.",
  "Posicione-o: X = `-5`, Y = `-2.9`.",
  "Desça em **{N:Réglages}** até **{N:Comportement}**. Toque em **{N:Tombe (gravité)}** e escolha **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Uma única escolha, e o duende já sabe correr e pular"),
 ("p", "Toque em **{N:▶  Jouer}**, no alto à direita. Os botões **<**, **>** e **{N:Saut}** já estão lá: seu duende corre e pula! Toque em **{N:Arrêter}** para voltar."),
 ("tip", "Tem seus próprios desenhos? Escolha **{N:Mes images}** no mesmo menu."),

 ("h2", "4. Adicionar três moedas", "pieces"),
 ("ol", [
  "Adicione uma **{N:Pièce}**, do mesmo jeito que o duende.",
  "Na caixa **{N:Tag}**, bem no alto de **{N:Réglages}**, escreva `coin`. Uma etiqueta diz ao jogo que este objeto é uma moeda.",
  "Coloque a largura em `1` e posicione-a: X = `-1`, Y = `-2`.",
  "Toque em **{N:Dupliquer}**: a cópia já tem a mesma etiqueta. Posicione-a: X = `2`, Y = `-1.5`. Vai ser preciso pular para pegá-la.",
  "Toque em **{N:Dupliquer}** mais uma vez: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "As três moedas têm a mesma etiqueta: coin (a terceira está escondida pela janela, à direita)"),

 ("h2", "5. Mostrar a pontuação", "score"),
 ("p", "A pontuação é um número que o jogo precisa lembrar. Ela fica em uma **variável**: uma caixa com um nome."),
 ("ol", [
  "À esquerda, toque em **{N:Variables...}** e depois em **{N:+ Variable}**.",
  "Escreva o nome `score`, não mude mais nada e toque em **{N:Valider}**. Feche a janela.",
  "Toque em **{N:+ Ajouter...}**, depois em **{N:Textes}**, **{N:Texte}** e **{N:Ajouter}**. Coloque-o no alto: X = `0`, Y = `3.5`.",
  "Na caixa **{N:Le texte}**, escreva `Pontos: {score}`.",
 ]),
 ("tip", "Durante o jogo, `{score}` é trocado sozinho pelo número. Não esqueça as chaves { }."),

 ("h2", "6. Pegar as moedas com 3 nós", "noeuds"),
 ("p", "É aqui que outros escreveriam código. Você só liga três cartões. Toque em **{N:Nœuds}**, no alto."),
 ("img", "premier_jeu/{langue}/5.jpg", "\"Quando o duende toca em uma moeda, destruir a moeda e somar 1 à pontuação\""),
 ("ol", [
  "Toque no **+** grande e depois em **{N:Quand touche un tag}** em **{N:Événements}**. No cartão, escolha **{N:Lutin}**; toque na caixa **{N:Tag}**, depois em **coin** na lista, e feche com o X.",
  "Coloque o dedo na setinha à direita do cartão, puxe o fio para a direita e solte em um lugar vazio. O menu se abre: escolha **{N:Objets}** e depois **{N:Détruire}**. Os dois cartões já estão ligados!",
  "Em **{N:Détruire}**, escolha **{N:L'objet concerné}**: é a moeda que acabou de ser tocada.",
  "Puxe um fio a partir de **{N:Détruire}**: **{N:Variables}** e depois **{N:Ajouter à variable}**. Ele já soma 1 a **score**.",
 ]),
 ("p", "Toque em **{N:▶  Jouer}**: as moedas desaparecem e a pontuação sobe."),

 ("h2", "7. Mostrar \"Ganhou!\"", "gagne"),
 ("ol", [
  "Puxe um fio a partir de **{N:Ajouter à variable}**: **{N:Conditions}** e depois **{N:Si variable}**.",
  "Deixe **score** e **{N:est au moins}** e troque `0` por `3`.",
  "Puxe um fio a partir da saída **{N:oui}**: **{N:Affichage et sons}** e depois **{N:Afficher}**. Escreva `Ganhou!` na caixa.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Se a pontuação for pelo menos 3, mostrar \"Ganhou!\""),

 ("h2", "8. Colocar um céu azul", "ciel"),
 ("p", "Volte para **{N:Scène}**, toque em **{N:Réglages de la scène...}**, na aba **{N:Ambiance}** e em **{N:Changer}** ao lado de **{N:Fond pendant le jeu}**. Escolha um azul."),
 ("img", "premier_jeu/{langue}/8.jpg", "Três moedas: você ganhou!"),

 ("h2", "9. Criar o APK do seu jogo", "apk"),
 ("p", "Um **APK** é o arquivo que instala um jogo no Android. O YopNext o cria direto no seu tablet ou celular, sem computador."),
 ("ol", [
  "Toque em **{N:Projet}** e depois em **{N:Publier le jeu (APK, page web)...}**",
  "Confira o nome do jogo e toque em **{N:Exporter le jeu en APK (Android)}**. Escolha onde guardar o arquivo.",
  "Abra o arquivo para instalar seu jogo. O Android pede uma permissão: é normal para um jogo que não vem da Play Store.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "Um APK para Android, ou uma página web que abre em qualquer lugar"),
 ("tip", "Está usando um PC? O APK é feito em um aparelho Android: [passe seu projeto de um para o outro](guide:pc#passer). O PC pode criar um jogo para Windows (.exe) ou uma página web."),

 ("h2", "Perguntas frequentes", "questions"),
 ("ul", [
  "**É mesmo grátis?** Sim, o YopNext é baixado de graça e não tem propaganda.",
  "**Preciso de um computador?** Não. Todo este tutorial é feito com o dedo, em um tablet ou celular.",
  "**Dá para fazer um jogo em 3D?** Sim, com os mesmos nós: no começo, escolha **3D** em vez de 2D.",
  "**Como dou meu jogo a um amigo?** Envie o arquivo APK: para jogar, não é preciso ter o YopNext.",
  "**Posso publicar o jogo no Google Play?** Não diretamente: o Google Play pede outro formato, o AAB, que o YopNext ainda não cria. Você pode compartilhar o APK ou a página web.",
 ]),

 ("h2", "E agora?", "suite"),
 ("ul", [
  "Adicione um inimigo, vidas, uma segunda fase ou música: cada ideia tem sua mini ficha em [As bases com os nós](guide:bases).",
  "Pinte um cenário de verdade com o dedo: [Pintar um cenário (2D)](guide:pinceau-2d).",
  "Ajuste a velocidade e o pulo do duende: [O comportamento de um objeto](guide:comportement).",
  "Abra um jogo pronto e veja como funciona: aba **{N:Exemples}**, na [tela inicial](guide:accueil).",
 ]),
]
