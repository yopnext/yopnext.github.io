"""Guide « Parcours » (YopNext), langue pt. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Desenhar o caminho dos inimigos'
MENU = 'Criar um percurso'
SOUS_TITRE = 'Guia · com imagens'
DESCRIPTION = 'No YopNext, desenhe com o dedo o caminho que os inimigos, um carro ou um guarda seguem: curvas, cruzamentos, pausas. O nó «Seguir o percurso» faz o resto.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 309.'
PIED = 'YopNext · Criar um percurso'
BLOCS = [
 ('h2', 'Para que serve', 'but'),
 ('p', 'Monstros que avançam para o seu castelo, um guarda na ronda, um trem nos trilhos: você desenha um **percurso** com o dedo na cena e os seus objetos o seguem sozinhos. Ele fica invisível durante o jogo.'),
 ('h2', '1. Desenhar o caminho', 'dessiner'),
 ('ol', ['Numa cena 2D, toque em **{N:+ Ajouter...}** e depois em **{N:Créer un parcours}**.', 'Já existe um caminho de 3 pontos. Toque na cena: ele continua até o seu dedo.', 'Arraste um ponto para movê-lo, ou um pequeno **+** para adicionar um no meio.']),
 ('img', 'parcours_1.jpg', 'O caminho chega com 3 pontos: verde o início, vermelho a chegada'),
 ('h2', '2. Fazer um cruzamento', 'carrefour'),
 ('ol', ['Toque num ponto do caminho: uma **seta azul** aparece ao lado.', 'Puxe essa seta para um lugar vazio: ela cria uma segunda saída. Puxe até outro ponto: ela se liga a ele.', 'O ponto vira um losango e a janela pergunta como escolher a saída.']),
 ('ul', ['**{N:Au hasard}**: ajuste a chance de cada saída com − e +.', '**{N:Chacun son tour}**: o primeiro pega a saída 1, o seguinte a saída 2, e assim por diante.', '**{N:Selon une variable}**: a variável vale 1, é a saída 1; vale 2, é a saída 2. Prático para um desvio de trilhos.']),
 ('img', 'parcours_2.jpg', 'Um cruzamento com duas saídas: o losango é o ponto escolhido'),
 ('h2', '3. Ajustar o caminho', 'regler'),
 ('ul', ['**{N:Attendre ici}**: o objeto para alguns segundos nesse ponto.', '**{N:Départ ici}**: o caminho começa nesse ponto.', '**{N:Enlever le point}**: os vizinhos se juntam.', '**{N:Virages arrondis}**: ele vira suavemente em vez de virar de uma vez.', '**{N:Voir passer}**: bolinhas percorrem o caminho, sem iniciar o jogo.', '**{N:Fini}** guarda o percurso. Para voltar a ele: toque nele e depois em **{N:Modifier le parcours...}** na janela **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, com curvas suaves'),
 ('h2', '4. Fazer seguir', 'suivre'),
 ('ol', ['Nos nós, adicione **{N:Suivre le parcours}** depois do evento que quiser.', 'Escolha o objeto e depois o percurso: o primeiro da cena já está escolhido.', 'Inicie o jogo: o objeto vai para o início e parte.']),
 ('ul', ['No fim: **{N:Une fois}** ele para, **{N:En boucle}** ele recomeça, **{N:Aller-retour}** ele volta pelo mesmo caminho.', 'Em grupo: **{N:En file}**, **{N:Chacun sa voie}** lado a lado, ou **{N:Ils se dépassent}** quando um é mais rápido.', 'A imagem: **{N:Image retournée}** quando vai para a esquerda, ou **{N:Image qui tourne}** para um carro visto de cima.']),
 ('img', 'parcours_4.jpg', 'O nó: o objeto, o percurso, o que faz no fim, a velocidade'),
 ('h2', '5. Quando ele chega', 'arrivee'),
 ('p', 'O nó **{N:Quand arrive au bout du chemin}** dispara a cada chegada: tire uma vida e depois destrua o inimigo, por exemplo. Para uma onda de monstros, crie cópias com **{N:Faire apparaître}** e faça cada cópia seguir o percurso.'),
 ('h2', '6. Usar em outra cena', 'autre-scene'),
 ('p', '**{N:Fini}** também guarda o percurso nos arquivos do projeto: **{N:Assets...}**, pasta **{N:Parcours}**. Lá você pode renomeá-lo, duplicá-lo ou excluí-lo.'),
 ('ul', ['Abra a outra cena e depois **{N:Assets...}**, pasta **{N:Parcours}**: escolha-o e toque em **{N:Placer}**.', 'É uma **cópia**: mudá-la não muda o percurso da primeira cena.', '**{N:Modifier}** abre o desenho de novo, se esse percurso estiver na cena aberta.']),
 ('img', 'parcours_5.jpg', 'A pasta dos percursos, com um pequeno desenho de cada caminho'),
 ('h2', 'Bom saber', 'savoir'),
 ('ul', ['Um caminho que volta ao início dá voltas sem fim: não tem chegada.', '**{N:Course (en boucle)}** funciona num caminho que dá a volta, sem cruzamento.', 'O percurso é um objeto da lista: você pode movê-lo, aumentá-lo ou duplicá-lo.', 'Só nas cenas 2D. Em 3D, use **{N:Étapes par tag}**: objetos com a mesma etiqueta servem de etapas.']),
 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Para deter os seus personagens: [a zona de vários pontos](guide:zone-points). Outras formas de se mover: [o comportamento](guide:comportement).'),
]
