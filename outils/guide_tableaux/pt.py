"""Guide « tableaux » (YopNext), langue : pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "As tabelas de dados no YopNext"
MENU = "Tabelas de dados"
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = "Guardar os monstros, as armas ou os preços de uma loja em uma tabela, e usar tudo no jogo com os nós do YopNext."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 304. As capturas estão em francês."
PIED = "YopNext · Tabelas de dados"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Uma tabela guarda informações em ordem: uma linha por monstro, uma coluna por característica (vida, ataque...). Você muda um número em um só lugar e o jogo inteiro acompanha. Muito prático para inimigos, armas, uma loja ou um quiz."),
 ('img', 'tableaux_1.jpg', "O exemplo “Monstros” do YopNext: 5 monstros, 7 colunas"),
 ('h2', "Criar uma tabela", 'creer'),
 ('ol', [
  "Toque em **{N:Outils}** → **{N:Tableaux de données...}** e depois em **{N:+ Nouveau tableau}**. Para treinar, toque em **{N:Créer l'exemple « Monstres »}**.",
  "Toque no **+** no alto à direita para adicionar uma coluna. Dê a ela um nome e um tipo: **{N:Texte}**, **{N:Nombre}** ou **{N:Oui / Non}**.",
  "Toque em **{N:+ Ajouter une ligne}**, embaixo, para cada monstro ou item.",
  "Toque em uma casa para escrever nela, e em **{N:Terminé}** quando tudo estiver preenchido.",
 ]),
 ('img', 'tableaux_2.jpg', "Ao tocar no nome de uma coluna: você muda o nome e o tipo, ou apaga a coluna"),
 ('tip', "Toque no nome de uma linha para copiar, subir, descer ou apagar."),
 ('h2', "Dar os valores a um monstro", 'remplir'),
 ('p', "O mais simples: um nó preenche todas as variáveis do objeto de uma vez."),
 ('ol', [
  "Escolha o monstro e dê a ele variáveis de objeto com **os mesmos nomes das colunas**: “life”, “attack”. Está tudo explicado em [As variáveis](guide:variables).",
  "Coloque o nó **{N:Remplir depuis le tableau}**: escolha o monstro, a tabela, e escreva o nome da linha.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "O monstro pega a vida e o ataque do Orc: 30 e 6"),
 ('tip', "Maiúsculas e acentos não contam: a coluna “Life” preenche a variável “life”."),
 ('h2', "Um monstro ao acaso", 'hasard'),
 ('p', "Em vez do nome, a linha aceita um número: 1 é a primeira. Toque no losango verde de **{N:Ligne}** e ligue **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Com 3 linhas na tabela: um número de 1 a 3"),
 ('h2', "Ler uma única casa", 'lire'),
 ('p', "O nó verde **{N:Case du tableau}** dá uma casa: escreva a linha e a coluna. Ele se liga a qualquer casa de outro nó."),
 ('img', 'tableaux/{langue}/lire.png', "A variável “price” pega o preço da espada: 50"),
 ('h2', "Mostrar a tabela inteira: uma loja", 'liste'),
 ('p', "O nó **{N:Pour chaque ligne}** refaz a mesma coisa para cada linha. Você precisa da tabela “Shop” (Name, price) e de um objeto {N:Texte} chamado “row”, colocado fora da tela: é o modelo."),
 ('img', 'tableaux_3.jpg', "O resultado no jogo: uma linha de texto por artigo"),
 ('img', 'tableaux/{langue}/boutique.png', "A receita completa"),
 ('ol', [
  "**{N:Pour chaque ligne}**: a saída de cima roda uma vez por artigo.",
  "**{N:Créer une copie à}**: uma cópia do texto. **{N:Numéro en cours}** × -1 coloca a cópia 1 metro mais abaixo a cada vez.",
  "**{N:Modifier le texte}** de **{N:L'objet concerné}** (a cópia): **{N:Élément en cours}** dá o nome da linha, “Sword”.",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** acrescenta o preço.",
 ]),
 ('tip', "Adicione um artigo à tabela: ele aparece na loja, sem mexer nos nós."),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**O monstro fica com os valores antigos**: a variável não tem o mesmo nome da coluna, ou é uma variável do jogo. Precisa ser uma variável **do objeto**.",
  "**Não acontece nada, ou fica vazio**: o nome da linha não está escrito como na tabela. Cuidado com os espaços.",
  "**Todas as linhas estão no mesmo lugar**: ligue o cálculo em **Y**, não em X.",
  "**Quero mudar uma casa durante o jogo**: uma tabela não muda durante a partida. Copie o valor para uma variável e mude a variável.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra “O bestiário”: cinco monstros saem de uma tabela, com cor, tamanho e grito. Leia também [As variáveis](guide:variables)."),
]
