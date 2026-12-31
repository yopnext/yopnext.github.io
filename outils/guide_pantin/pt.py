"""Guide « Le pantin physique » (YopNext), langue pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "O boneco físico"
MENU = "Boneco físico"
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = "Ligar imagens entre si no YopNext para fazer um buggy, um guindaste, uma ponte ou um boneco de pano: rodas, molas, cordas, motores, teste com o dedo e nós."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 302."
PIED = "YopNext · Boneco físico"
BLOCS = [
 ('h2', "Para que serve", 'but'),
 ('p', "Um boneco físico é feito de várias imagens ligadas entre si. Elas caem, rolam e balançam de verdade. Você pode fazer um buggy, um guindaste, uma ponte, um boneco de pano... É para as cenas 2D."),
 ('img', 'pantin_1.jpg', "A ferramenta Boneco: as peças à esquerda, as ligações embaixo, os ajustes à direita"),
 ('tip', "Para um personagem que você mesmo anima (andar, acenar), escolha **{N:Animé}**."),
 ('h2', "1. Adicionar as peças", 'pieces'),
 ('ol', [
  "Toque em **{N:Outils}** e depois em **{N:Pantin...}** No alto, à esquerda, escolha **{N:Physique}**.",
  "Toque em **{N:Ajouter des morceaux}** e escolha suas imagens, ou pegue outras do seu aparelho com **{N:Importer...}** É preciso uma imagem por peça: chassi, roda, cabeça...",
  "Arraste as peças para montá-las. Duas peças que se tocam devem se sobrepor um pouco.",
 ]),
 ('tip', "Só tem uma imagem? **{N:Découper un personnage}** corta a imagem em pedaços."),
 ('h2', "2. Ligar as peças", 'liaisons'),
 ('p', "Abra a aba **{N:Physique}**. Toque em uma ligação embaixo e depois no lugar onde duas peças se sobrepõem. Para a mola, a corda e a polia, deslize o dedo de uma peça até a outra."),
 ('img', 'pantin/{langue}/liaisons.jpg', "O exemplo “Todas as ligações”: uma ligação por quadro"),
 ('table', ["Ligação", "O que ela faz", "Para fazer"], [
  ["{N:Charnière}", "A peça gira em torno de um ponto.", "Um braço, uma porta"],
  ["{N:Soudure}", "As duas peças ficam coladas. Com **{N:Souple}**, elas balançam um pouco.", "Uma cabeça no pescoço"],
  ["{N:Ressort}", "Ela estica, encolhe e volta.", "Um amortecedor"],
  ["{N:Corde}", "Ela segura a peça sem empurrar.", "Uma bola de demolição, uma lanterna"],
  ["{N:Roue}", "A peça rola, com suspensão e motor.", "Um carro"],
  ["{N:Glissière}", "A peça desliza ao longo de uma linha.", "Um elevador, um pistão"],
  ["{N:Poulie}", "Quando uma peça sobe, a outra desce.", "Um contrapeso"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** liga sozinho as peças que se sobrepõem. Uma peça redonda vira uma roda."),
 ('h2', "3. Ajustar", 'regler'),
 ('p', "Toque no círculo de uma ligação, ou em uma peça: os ajustes aparecem à direita."),
 ('ul', [
  "**{N:Moteur}**: a roda ou a dobradiça gira sozinha. Uma dobradiça também pode mirar um ângulo, como o braço de um guindaste.",
  "**{N:Raideur}** e **{N:Amortissement (%)}**: quanto mais rígido, menos amassa; quanto mais amortecido, mais rápido para de quicar.",
  "**{N:Peut casser}**: a ligação se solta se a batida for forte demais.",
  "**{N:Fixe}**: a peça não se move mais, as outras se movem em volta dela.",
  "**{N:Poids}**, **{N:Rebond (%)}** e **{N:Frottement}** são ajustados em cada peça. Com mais atrito, uma roda agarra melhor a estrada.",
  "**{N:Se prend au doigt}**: este ajuste aparece quando nada está escolhido. Em **{N:Oui}**, o jogador pega as peças durante o jogo, até várias ao mesmo tempo.",
 ]),
 ('img', 'pantin_2.jpg', "O motor da roda dianteira: sua velocidade e sua força"),
 ('h2', "4. Testar e colocar", 'essayer'),
 ('ol', [
  "Toque em **{N:Essayer}**. Pegue uma peça com o dedo e puxe. **{N:Ralenti}** mostra bem o que acontece, **{N:Secouer}** verifica se tudo aguenta.",
  "Toque em **{N:Arrêter}**, corrija se precisar e depois toque em **{N:Enregistrer}**.",
  "Toque em **{N:Poser dans la scène}**. Também é preciso um chão: um objeto cujo comportamento é **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Durante o teste, o buggy anda em um chão cheio de lombadas"),
 ('h2', "5. Comandar com nós", 'noeuds'),
 ('p', "Quatro nós foram feitos para ele. Eles estão na família **{N:Physique}**, em **{N:Pantin physique}**. Em **{N:Pièce (vide : toutes)}**, escreva o nome de uma peça, ou deixe vazio para todas."),
 ('img', 'pantin/{langue}/rouler.png', "O buggy avança enquanto o botão da direita está apertado"),
 ('ul', [
  "**{N:Moteur du pantin}**: a velocidade, em voltas por segundo. Um número negativo faz andar para trás, 0 desliga o motor. Se a dobradiça mira um ângulo, escreva esse ângulo.",
  "**{N:Casser une liaison (pantin)}**: a peça se solta.",
  "**{N:Changer une pièce (pantin)}**: mostrar, esconder, aumentar uma peça ou deixá-la mais pesada.",
  "**{N:Régler une liaison (pantin)}**: mudar a rigidez, o amortecimento ou a força do motor.",
 ]),
 ('tip', "Na ferramenta, o motor deve estar em **{N:Oui}**, senão **{N:Moteur du pantin}** não faz nada. Coloque a velocidade em 0 para o buggy esperar o jogador."),
 ('h2', "Se não funcionar", 'souci'),
 ('ul', [
  "**A ligação não fica**: toque em um lugar onde duas peças se sobrepõem.",
  "**Uma peça cai sozinha**: nenhuma ligação a segura.",
  "**Tudo cai no vazio**: o chão não é **{N:Solide (ne bouge pas)}**.",
  "**O carro não anda**: aumente **{N:Force du moteur}**, ou o atrito das rodas.",
  "**Faltam peças**: um boneco físico tem no máximo 24.",
 ]),
 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Em **{N:Exemples}**, abra “Todas as ligações” para pegar tudo com o dedo, e “A oficina do buggy” para ver um jogo completo. Para prender dois objetos comuns, há também o nó **{N:Relier}**."),
]
