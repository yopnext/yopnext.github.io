TITRE = 'Fazer uma moto voadora para dirigir no YopNext'
MENU = 'Fazer uma moto voadora (3D)'
SOUS_TITRE = 'Guia · com capturas'
DESCRIPTION = 'Uma moto voadora ou uma nave 3D que flutua acima do chão, segue as ladeiras e se inclina nas curvas no YopNext: comandos, ajustes, turbo e nós.'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 318. As capturas estão em francês.'
PIED = 'YopNext · Fazer uma moto voadora (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'A moto já pronta', 'prete'),
 ('ol', [
  'Em uma cena 3D, toque em **{N:+ Ajouter...}** e depois em **{N:Moto volante}**.',
  'Toque em **{N:▶  Jouer}**. Ela flutua **sem nenhum nó**, e a câmera a segue.',
 ]),
 ('img', 'vaisseau_1.jpg', 'O jogo “Motos do deserto”, que você pode abrir em {N:Exemples}'),

 ('h2', 'Dirigir', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: ela avança. **{N:Freiner}**: ela desacelera, mas nunca anda para trás.',
  '**{N:Reculer}**: um botão separado, para se soltar.',
  '**<** e **>**: ela vira e se inclina. Se o dedo escorregar para fora do botão, ela continua virando até você levantá-lo.',
  'No PC: as setas do teclado.',
 ]),
 ('p', 'Ela segue as ladeiras sozinha e nunca capota. Um penhasco íngreme demais a faz parar.'),

 ('h2', 'Os ajustes', 'reglages'),
 ('p', 'Escolha a moto. Em **{N:Réglages}**, parte **{N:Comportement}**, toque em **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'O modo de se mover {N:Vaisseau} e seus ajustes'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: a distância entre o chão e a moto.',
  '**{N:Penche (°)}**: o quanto ela se deita nas curvas. 0 = ela fica reta.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** e **{N:Freins}**: quanto maior o número, mais ela corre, arranca ou freia.',
  '**{N:Adhérence (%)}**: quanto menor o número, mais ela escorrega de lado nas curvas.',
 ]),
 ('tip', 'Os **{N:Commandes}** são os mesmos do carro: botões, joystick ou inclinar o aparelho. Leia [Fazer um carro](guide:voiture#reglages).'),

 ('h2', 'Com o seu próprio modelo 3D', 'modele'),
 ('p', 'Importe seu modelo e coloque-o na cena. Em **{N:Réglages}**, parte **{N:Comportement}**, escolha **{N:Vaisseau}**. Serve para uma moto, uma nave, um tapete voador...'),

 ('h2', 'O turbo', 'turbo'),
 ('p', 'Coloque um objeto na pista, por exemplo uma seta, e dê a ele a tag `turbo`. Depois adicione estes dois nós:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'A moto toca em uma seta: 45 km/h a mais durante 1,3 segundo'),
 ('p', 'O nó **{N:Turbo (véhicule 3D)}** também funciona com um carro. Frear corta o efeito.'),

 ('h2', 'Comandar a moto com nós', 'commander'),
 ('p', 'O nó **{N:Commander le véhicule (3D)}** dirige no lugar do jogador. Exemplo: a moto espera 3 segundos antes de sair.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Uma largada parada, como em uma corrida de verdade'),
 ('ul', [
  "**{N:L'arrêter}**: ela freia e não responde mais. **{N:Laisser conduire}**: o jogador volta a dirigir.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: para uma cena de cinema ou um piloto seu.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: só a direção.',
  '**{N:Remettre sur la piste}**: ela volta ao meio do circuito, parada, no sentido certo.',
 ]),
 ('att', 'Uma ordem dura até **{N:Laisser conduire}**. Se o jogador não consegue mais dirigir, é esse nó que falta.'),
 ('p', 'Seu personagem também pode subir na moto e descer (versão 319): leia [Entrar em um veículo](guide:monter).'),

 ('h2', 'Se não funcionar', 'souci'),
 ('ul', [
  '**{N:Vaisseau} não está na lista**: só existe em uma cena 3D.',
  '**Ela vai para trás quando acelero**: a frente do seu modelo está do lado errado. Vire-o em um programa 3D, ou use outro.',
  '**Ela atravessa uma parede**: ajuste a parede para **{N:Solide (ne bouge pas)}**.',
  '**O turbo não faz nada**: a tag do objeto e a do nó devem ser escritas do mesmo jeito.',
 ]),

 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Adicione adversários: [Fazer uma corrida](guide:course). Desenhe seus próprios botões e cole-os nas bordas da tela: [Botões e interface](guide:interface#hud). Desenhe o deserto: [Terreno 3D](guide:terrain).'),
]
