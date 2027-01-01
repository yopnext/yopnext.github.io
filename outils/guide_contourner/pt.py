TITRE = 'Inimigos que contornam as paredes no YopNext'
MENU = 'Inimigos que contornam as paredes (2D)'
SOUS_TITRE = 'Guia · com capturas'
DESCRIPTION = 'No YopNext, um inimigo encontra sozinho o caminho até o herói: contorna as paredes e passa pelas portas abertas. Com um único nó, ou sem nós com uma patrulha.'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 320. As capturas estão em francês.'
PIED = 'YopNext · Inimigos que contornam as paredes (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Em uma masmorra ou um labirinto visto de cima, o inimigo procura o caminho sozinho. Não há casas nem pontos para colocar: ele olha as suas paredes.'),
 ('img', 'contourner_1.jpg', 'O vermelho contornou as paredes para chegar ao herói azul. O cinza vai reto: fica preso'),

 ('h2', 'Com um nó', 'noeud'),
 ('ol', [
  'Coloque o seu herói e deixe-o em **{N:Personnage vu de dessus}**. Deixe as paredes em **{N:Solide (ne bouge pas)}**.',
  'Coloque o inimigo e deixe-o também em **{N:Personnage vu de dessus}**, com **{N:Commandes}** em **{N:Aucune}**.',
  'Nos nós, ligue **{N:Au démarrage}** a **{N:Poursuivre}**: primeiro o inimigo, depois o herói.',
  'Toque em **{N:▶  Jouer}** e esconda-se atrás de uma parede: ele dá a volta.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Dois nós bastam'),
 ('ul', [
  '**{N:Contourne les murs}** ou **{N:Va tout droit}**: um nó novo contorna. Nos seus projetos antigos nada muda: ele vai reto até você escolher o outro.',
  "**{N:Sans passage : s'approche}**: se tudo estiver fechado, ele chega o mais perto possível do herói.",
  '**{N:Sans passage : attend}**: se tudo estiver fechado, ele para. Volta a andar assim que uma passagem se abre.',
 ]),

 ('h2', 'Um guarda que faz a ronda, sem nós', 'patrouille'),
 ('ol', [
  'Deixe o guarda em **{N:Patrouille}** e toque em **{N:Réglages...}**.',
  'Coloque **{N:Départ vers}** em **{N:Haut}** ou **{N:Bas}**: assim ele pode ir em todas as direções.',
  'Escreva uma distância em **{N:Poursuit le héros (m)}**, por exemplo `5`.',
  "Aparecem dois ajustes: **{N:Devant un mur}** (escolha **{N:Contourne}**) e **{N:Sans passage}** ({N:S'approche} ou {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'A patrulha e seus dois ajustes: {N:Devant un mur} e {N:Sans passage}'),
 ('p', 'Quando o herói está longe demais, o guarda volta ao seu lugar contornando as paredes e retoma a ronda.'),

 ('h2', 'O que conta como parede', 'murs'),
 ('ul', [
  'Os objetos em **{N:Solide (ne bouge pas)}**, o cenário sólido pintado com o pincel e as [zonas de vários pontos](guide:zone-points) que bloqueiam.',
  'Não é parede: o **{N:Décor (traversable)}**, nem um objeto com **{N:Capteur (détecte, sans choc)}** marcado.',
  'Uma caixa em **{N:Tombe (gravité)}** também não é parede: o inimigo a empurra.',
  'O inimigo leva em conta o próprio tamanho: um monstro grande não passa por um buraco pequeno.',
 ]),
 ('tip', 'Uma porta que se abre ou se fecha durante o jogo muda o caminho dele: ele procura outro sozinho.'),

 ('h2', 'Se não funcionar', 'souci'),
 ('ul', [
  '**Ele fica preso na parede**: veja se o nó está em **{N:Contourne les murs}**.',
  '**Ele não se mexe**: talvez a passagem seja estreita demais para ele. Diminua o inimigo ou alargue o corredor.',
  '**Ele atravessa as paredes**: suas paredes estão em **{N:Décor (traversable)}**. Deixe-as em **{N:Solide (ne bouge pas)}**.',
  '**Não vejo {N:Devant un mur}**: é preciso **{N:Départ vers}** em **{N:Haut}** ou **{N:Bas}**, e uma distância em **{N:Poursuit le héros (m)}**.',
  '**Meu jogo é visto de lado, ou em 3D**: aí o inimigo vai sempre reto.',
  '**Meus inimigos ficam uns em cima dos outros**: eles contornam as paredes, mas não desviam uns dos outros.',
 ]),

 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Em **{N:Exemples}**, abra “Os guardas da masmorra” e feche a porta para vê-los mudar de caminho. Leia também [Comportamento](guide:comportement#patrouille) e [Pintar um cenário](guide:pinceau-2d).'),
]
