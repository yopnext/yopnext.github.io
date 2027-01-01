TITRE = 'Entrar em um veículo e sair no YopNext'
MENU = 'Entrar em um veículo (3D)'
SOUS_TITRE = 'Guia · com capturas'
DESCRIPTION = 'Seu personagem anda, entra em um carro ou sobe em uma moto voadora, dirige e depois sai no YopNext: a caixa a marcar, o motorista visível, os botões e os nós.'
DEPUIS = 'ℹ️ Para o YopNext, a partir da versão 319. As capturas estão em francês.'
PIED = 'YopNext · Entrar em um veículo (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Sem nenhum nó', 'simple'),
 ('ol', [
  'Em uma cena 3D, toque em **{N:+ Ajouter...}** e coloque **{N:Chevalier animé}**, depois **{N:Voiture}** ou **{N:Moto volante}**.',
  'Escolha o veículo. Em **{N:Réglages}**, parte **{N:Comportement}**, toque em **{N:Réglages...}**.',
  'Marque **{N:On peut monter dedans}**.',
  'Toque em **{N:▶  Jouer}**. Aproxime o personagem do veículo: o botão **{N:Monter (véhicule)|Monter}** aparece. Ao volante, ele vira **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Ao lado do caminhão: o botão {N:Monter (véhicule)|Monter} aparece'),
 ('p', 'Os botões e a câmera passam sozinhos do personagem para o veículo. Enquanto não há ninguém dentro, ele espera estacionado, com o motor desligado. No PC: a tecla E.'),

 ('h2', 'Ver o motorista', 'conducteur'),
 ('p', 'O ajuste **{N:Conducteur}** oferece **{N:Caché}** (o personagem some dentro do veículo) ou **{N:Visible}** (ele aparece sentado em cima, para uma moto ou um kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. O cavaleiro está sentado na moto'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: sobe ou desce o personagem no assento.',
  '**{N:Siège avant (m)}**: leva o personagem para a frente, ou para trás com um número negativo.',
 ]),
 ('tip', 'Seu personagem se senta se o modelo 3D dele tiver uma animação cujo nome começa com `Sit`. O cavaleiro incluído tem uma. Senão, ele fica em pé.'),

 ('h2', 'Seu próprio botão', 'bouton'),
 ('p', "Na sua cena HUD, coloque um **{N:Bouton d'action}** e escolha **{N:Monter / descendre (véhicule)|Monter / descendre}** em **{N:Ce bouton fait}**. Ele substitui o botão incluído."),
 ('p', 'Seus outros botões só aparecem quando servem: os pedais ao volante, o pulo a pé.'),

 ('h2', 'Com nós', 'noeuds'),
 ('p', 'O nó **{N:Quand on monte / descend (3D)}** inicia o que você quiser nesse momento: uma mensagem, um barulho, uma música.'),
 ('img', 'monter/{langue}/monte.png', 'Uma mensagem quando o personagem entra no carro'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: escolha o veículo, depois **{N:On monte}** ou **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: faz um personagem entrar ou sair. **{N:L'un ou l'autre}**: ele sai se estiver dentro; senão, entra.",
  '**{N:Si est dans un véhicule (3D)}**: duas saídas, sim e não. Exemplo: o guarda não ataca um jogador que está de carro.',
 ]),
 ('p', 'Com **{N:Monter (de loin)}**, o personagem entra mesmo estando do outro lado da cena. Exemplo: tocar no carro para entrar.'),
 ('img', 'monter/{langue}/toucher.png', 'Basta tocar no carro para entrar'),

 ('h2', 'Se não funcionar', 'souci'),
 ('ul', [
  '**Nenhum botão**: chegue mais perto e confira se a caixa está marcada.',
  '**Ainda nenhum botão**: o personagem deve estar em **{N:Personnage (joystick, saut)}**, e os **{N:Commandes}** dele não podem estar em **{N:Aucune}**.',
  '**O carro sai sem mim**: a caixa **{N:On peut monter dedans}** não está marcada.',
  '**A moto estacionada continua com o piloto**: ela vem de uma versão mais antiga. Apague o arquivo dela em **{N:Assets}** e coloque-a de novo.',
  '**Nada disso em 2D**: os veículos só existem em uma cena 3D.',
 ]),

 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Em **{N:Exemples}**, abra “Entrar em um veículo”: um cavaleiro, um caminhão e uma moto voadora. Leia também [Fazer um carro](guide:voiture) e [Fazer uma moto voadora](guide:vaisseau).'),
]
