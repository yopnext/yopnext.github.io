"""Guide « Zone à plusieurs points » (YopNext), langue pt. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Desenhar uma zona de vários pontos'
MENU = 'Zona de vários pontos'
SOUS_TITRE = "Guia · com imagens"
DESCRIPTION = 'No YopNext, desenha com o dedo uma parede invisível, a margem de um lago ou o limite do teu nível: proibido entrar, proibido sair ou simples deteção. E um botão mostra tudo o que bloqueia na cena.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 307."
PIED = 'YopNext · Zona de vários pontos'
BLOCS = [
 ('h2', 'Para que serve', 'but'),
 ('p', 'Uma parede invisível, a margem de um lago, uma falésia, o limite de todo o teu nível: a **zona de vários pontos** desenha-se com o dedo, diretamente na cena, com a forma que quiseres. É invisível durante o jogo.'),
 ('h2', '1. Desenhar a zona', 'dessiner'),
 ('ol', ['Numa cena 2D, toca em **{N:+ Ajouter...}** e depois em **{N:Zone à plusieurs points}**.', 'Aparece um retângulo de 4 pontos no meio do ecrã: arrasta os seus pontos para lhe dares a tua forma.', 'Preferes começar do zero? Toca em **{N:Tout effacer}** e depois na cena: cada toque põe um ponto, e tocar no primeiro ponto fecha o contorno.']),
 ('img', 'zone_points_0.jpg', 'A zona chega em retângulo: falta só mover os seus pontos'),
 ('tip', 'Com dois dedos moves a vista sem pôr nenhum ponto.'),
 ('h2', '2. Escolher o que ela faz', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (vermelho): ninguém pode entrar. Para uma parede, uma rocha, um lago.", '**{N:Interdit de sortir}** (azul): o que está dentro já não pode sair. Para o limite de um nível ou de uma arena.', '**{N:Ne bloque pas}** (verde): atravessa-se, mas ela sabe quando lhe tocam.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: a sombra está do lado para onde não se pode ir'),
 ('h2', '3. Mudar a forma', 'changer'),
 ('ul', ['Arrasta um ponto para o mover.', 'Arrasta um pequeno **+** para juntar um ponto nesse sítio.', 'Toca num ponto (fica branco) e depois em **{N:Enlever le point}**.', 'Um erro? As setas **↶** e **↷**, no cimo do ecrã.', '**{N:Fini}** arruma a zona. Para voltar: toca nela e depois em **{N:Modifier les points...}** na janela **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', 'Os pequenos + juntam um ponto; o ponto branco é o que acabou de ser tocado'),
 ('att', 'Se o contorno se cruzar, o YopNext avisa a laranja: enquanto se cruzar, a zona não bloqueia nada.'),
 ('h2', '4. Reagir quando lhe tocam', 'noeuds'),
 ('p', 'O nó **{N:Quand se touchent}** funciona com os três tipos: escolhe o teu herói e a zona. Com **{N:Interdit de sortir}**, dispara quando o herói chega à borda.'),
 ('h2', '5. Ver o que bloqueia', 'voir'),
 ('p', 'O teu herói para sem razão? Na barra de cima, toca no botão do pequeno muro de tijolos: tudo o que trava as personagens fica rodeado a vermelho, mesmo o que é invisível ou transparente. Toca outra vez para o apagar.'),
 ('img', 'zone_points_4.jpg', 'A vermelho: tudo o que é sólido na cena'),
 ('h2', 'Bom saber', 'savoir'),
 ('ul', ['A zona é um objeto da lista: podes movê-la, aumentá-la, rodá-la, duplicá-la.', 'Para a escolher com o dedo, toca no seu desenho: o interior, ou a borda para **{N:Interdit de sortir}**.', 'Só nas cenas 2D.']),
 ('h2', 'Para ir mais longe', 'plus'),
 ('p', 'Para a forma de uma só imagem, ajusta antes a sua [zona de contacto](guide:zone). As formas de mover: [o comportamento](guide:comportement).'),
]
