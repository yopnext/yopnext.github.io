TITRE = 'Fazer uma corrida 3D com adversários no YopNext'
MENU = 'Fazer uma corrida (3D)'
SOUS_TITRE = 'Guia · com capturas'
DESCRIPTION = 'Um circuito, adversários que dirigem sozinhos, a posição, as voltas e a chegada: uma corrida 3D completa no YopNext, com poucos nós.'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 318. As capturas estão em francês.'
PIED = 'YopNext · Fazer uma corrida (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Você precisa de um veículo para dirigir: [um carro](guide:voiture) ou [uma moto voadora](guide:vaisseau). Este guia acrescenta a corrida.'),
 ('img', 'course_1.jpg', 'A posição, a volta, o minimapa e o velocímetro de “Motos do deserto”'),

 ('h2', '1. O circuito', 'circuit'),
 ('ol', [
  'Coloque objetos pequenos, por exemplo **{N:Plaque}**, no meio da pista: um a cada 15 metros mais ou menos, e um a mais nas curvas.',
  'Dê a todos a mesma tag, por exemplo `track`.',
  'Desmarque **{N:Visible}**: o jogador não vai vê-los, mas o circuito funciona mesmo assim.',
 ]),
 ('att', 'Coloque-os **na ordem da corrida**: o que conta é a ordem da lista **{N:Objets de la scène}**. O primeiro é a linha de largada, e são necessários pelo menos 3.'),

 ('h2', '2. Os adversários', 'adversaires'),
 ('p', 'Adicione mais um carro ou uma moto, e depois estes dois nós:'),
 ('img', 'course/{langue}/rivale.png', 'O rival dá a volta no circuito, sem parar'),
 ('ul', [
  'Ele **dirige de verdade**: freia antes das curvas, segue as lombadas e volta à pista se ficar preso.',
  '**{N:Vitesse}** é em metros por segundo: 22 = cerca de 80 km/h. Forte demais para o jogador? Diminua esse número.',
  'Vários adversários: um nó **{N:Suivre le parcours}** para cada um, com uma velocidade um pouco diferente.',
 ]),

 ('h2', '3. A posição e a volta', 'place'),
 ('p', 'O nó verde **{N:Course (3D)}** sabe tudo sobre a corrida. Aqui, a variável `position` segue a posição do jogador. Mostre-a com um texto: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'A posição do jogador, 5 vezes por segundo'),
 ('ul', [
  '**{N:Sa place}**: 1 = ele está em primeiro.',
  '**{N:Son tour}**: a volta atual, 1 na largada.',
  '**{N:Ses tours finis}**: 0 na largada.',
  '**{N:Combien de concurrents}**: o jogador também conta.',
  '**{N:Distance à la piste (m)}**: para saber se ele saiu.',
 ]),
 ('tip', 'Cortar caminho não adianta: é preciso passar por todas as etapas. Na sua cena HUD, adicione também **{N:Mini-carte}** e **{N:Compteur de vitesse}**.'),

 ('h2', '4. A chegada', 'arrivee'),
 ('p', 'O evento **{N:Quand un tour est fini}** dispara a cada passagem pela linha. Depois de 3 voltas, a corrida acaba:'),
 ('img', 'course/{langue}/arrivee.png', 'Depois de 3 voltas: uma mensagem, e a moto para'),
 ('p', 'Para saber se ele ganhou, veja **{N:Sa place}** nesse momento.'),

 ('h2', '5. O jogador sai da pista', 'piste'),
 ('p', 'A cada segundo, verificamos se ele está longe. A mais de 20 metros, ele volta para o circuito:'),
 ('img', 'course/{langue}/piste.png', 'Perdido no deserto? De volta à pista'),

 ('h2', 'Se não funcionar', 'souci'),
 ('ul', [
  '**A posição fica em 0**: é preciso pelo menos um adversário com **{N:Suivre le parcours}**, em **{N:Course (en boucle)}** ou **{N:Course avec dépassements (en boucle)}**.',
  '**Os adversários vão para qualquer lado**: as etapas não estão na ordem. Veja a lista **{N:Objets de la scène}**.',
  '**Um adversário corta uma curva**: adicione uma etapa no meio da curva.',
 ]),

 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Em **{N:Exemples}**, abra “Motos do deserto”: 3 voltas contra 3 rivais, uma contagem regressiva, turbos e botões próprios. Tudo é feito com nós. Leia também [Câmera de uma cena 3D](guide:camera-3d) e [Motor, poeira e marcas](guide:objet#moteur).'),
]
