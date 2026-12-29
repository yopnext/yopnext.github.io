"""Guide « Parents, enfants et groupes » (YopNext), langue pt. Mise en forme : voir outils/generer_site.py."""
TITRE = "Pais, filhos e grupos"
MENU = "Pais e grupos"
SOUS_TITRE = "Guia · com capturas de tela"
DESCRIPTION = "No YopNext, um objeto pode ter um pai: a espada segue o herói, a barra de vida segue o inimigo. Os grupos arrumam a lista de objetos e podem ser escondidos ou bloqueados com um só toque."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Para o YopNext, a partir da versão 294."
PIED = "YopNext · Pais e grupos"
BLOCS = [

 ('h2', "Para que serve", 'but'),
 ('p', "Um **filho** segue o seu **pai**: quando o pai se move, gira, cresce ou se vira, o filho faz a mesma coisa. É perfeito para uma espada na mão de um herói, um chapéu, uma barra de vida em cima de um inimigo ou as chamas de uma nave."),
 ('p', "Já um **grupo** não move nada: ele serve para arrumar a lista de objetos, como uma pasta."),

 ('h2', "1. Dar um pai a um objeto", 'parent'),
 ('p', "Há duas maneiras, escolha a que você preferir."),
 ('ul', [
  "**Pelo menu**: toque no objeto, abra **{N:Réglages}** e depois a parte **{N:Place}**. Bem embaixo, o menu **{N:Parent}** mostra os objetos da cena: toque naquele que deve ser o pai.",
  "**Arrastando**: em **{N:Objets de la scène}**, deixe o dedo parado um instante em uma linha e depois arraste-a para cima do objeto que deve ser o pai dela. Uma pequena etiqueta diz o que vai acontecer.",
 ]),
 ('img', 'parents_1.jpg', "“Sol 2” é arrastado para cima de “Plateforme”: a etiqueta avisa. À direita, o menu {N:Parent}"),
 ('tip', "Um erro? Toque em **↶**: tudo volta a ser como antes."),

 ('h2', "2. Ler a lista de objetos", 'liste'),
 ('ul', [
  "Um filho fica escrito embaixo do pai, um pouco para a direita, com um pequeno canto **└**.",
  "A seta **▼** na frente de um pai recolhe os filhos dele, para ganhar espaço. Toque nela de novo para vê-los outra vez.",
  "Um filho também pode ter os seus próprios filhos.",
 ]),

 ('h2', "3. Tirar um pai", 'enlever'),
 ('p', "No menu **{N:Parent}**, escolha **{N:(aucun)}**. Ou arraste a linha do filho para um lugar vazio da lista: a etiqueta diz **{N:libre}**."),
 ('img', 'parents_2.jpg', "O menu {N:Parent} aberto: {N:(aucun)} tira o pai"),

 ('h2', "4. O que o filho segue", 'suit'),
 ('ul', [
  "**A posição**: ele se move com o pai.",
  "**A rotação**: ele gira em volta do pai.",
  "**O tamanho**: ele cresce e encolhe com o pai.",
  "**O espelho** (em 2D): quando o herói se vira para ir para a esquerda, a espada dele passa para o outro lado.",
 ]),
 ('p', "Isso funciona no editor e durante o jogo. O filho continua livre: os seus nós ainda podem movê-lo, ele simplesmente é levado também pelo pai."),
 ('tip', "**{N:Dupliquer}** um pai copia também os filhos dele. Se você apagar um pai, os filhos não são apagados: eles sobem um nível."),

 ('h2', "5. Arrumar com grupos", 'groupes'),
 ('ul', [
  "Toque em um objeto e depois em **{N:Nouveau groupe}**: ele entra em um grupo novo.",
  "Para adicionar outro objeto, arraste a linha dele para cima do título do grupo, ou escolha o grupo no menu **{N:Groupe}** de **{N:Réglages}**.",
  "Toque no título do grupo para mudar o nome dele, ou em **{N:Défaire}** para tirá-lo (os objetos ficam).",
  "O olho e o cadeado do título escondem ou bloqueiam todos os objetos do grupo de uma vez.",
  "A seta **▼** recolhe o grupo.",
 ]),

 ('h2', "Bom saber", 'savoir'),
 ('ul', [
  "Um objeto não pode ser o pai do seu próprio pai: o YopNext não oferece essa escolha.",
  "Um filho não tem o menu **{N:Groupe}**: ele fica guardado junto com o pai.",
  "O espelho seguido funciona em 2D, com uma imagem ou uma série de imagens.",
  "Se o filho também se move com a física (ele cai, ele rola), ele é puxado pelos dois: prefira **{N:Décor (traversable)}** para um filho.",
 ]),

 ('h2', "Para ir mais longe", 'plus'),
 ('p', "Todos os ajustes da janela estão em [Os ajustes de um objeto](guide:objet). Para um objeto feito de várias peças que se reutiliza, veja [Criar um prefab](guide:prefab)."),
]
