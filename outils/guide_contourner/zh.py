TITRE = '在 YopNext 中让敌人绕过墙壁'
MENU = '会绕过墙壁的敌人（2D）'
SOUS_TITRE = '教程 · 附截图'
DESCRIPTION = '在 YopNext 里，敌人会自己找到通往主角的路：绕过墙壁，穿过打开的门。只要一个节点，或者用巡逻，完全不用节点。'
DEPUIS = 'ℹ️ 适用于 YopNext，版本 320 起。截图为法语界面。'
PIED = 'YopNext · 会绕过墙壁的敌人（2D）'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', '在俯视的地牢或迷宫里，敌人会自己找路。不用放格子，也不用放点：它会看你的墙。'),
 ('img', 'contourner_1.jpg', '红色的绕过墙壁，来到蓝色主角身边。灰色的走直线：被墙卡住了'),

 ('h2', '用一个节点', 'noeud'),
 ('ol', [
  '放好主角，设为 **{N:Personnage vu de dessus}**。把墙设为 **{N:Solide (ne bouge pas)}**。',
  '放好敌人，同样设为 **{N:Personnage vu de dessus}**，并把 **{N:Commandes}** 设为 **{N:Aucune}**。',
  '在节点页面，把 **{N:Au démarrage}** 连到 **{N:Poursuivre}**：先选敌人，再选主角。',
  '点 **{N:▶  Jouer}**，躲到墙后面：它会绕过来。',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', '两个节点就够了'),
 ('ul', [
  '**{N:Contourne les murs}** 或 **{N:Va tout droit}**：新节点会绕路。旧项目不会改变：在你改选之前，它仍然走直线。',
  "**{N:Sans passage : s'approche}**：如果到处都封住了，它会尽量靠近主角。",
  '**{N:Sans passage : attend}**：如果到处都封住了，它就停下。一有通路，它马上继续走。',
 ]),

 ('h2', '不用节点的巡逻守卫', 'patrouille'),
 ('ol', [
  '把守卫设为 **{N:Patrouille}**，然后点 **{N:Réglages...}**。',
  '把 **{N:Départ vers}** 设为 **{N:Haut}** 或 **{N:Bas}**：这样它就能朝各个方向走。',
  '在 **{N:Poursuit le héros (m)}** 里写一个距离，例如 `5`。',
  "会出现两个设置：**{N:Devant un mur}**（选 **{N:Contourne}**）和 **{N:Sans passage}**（{N:S'approche} 或 {N:Attend}）。",
 ]),
 ('img', 'contourner_2.jpg', '巡逻和它的两个设置：{N:Devant un mur} 和 {N:Sans passage}'),
 ('p', '主角离得太远时，守卫会绕过墙壁回到原位，继续巡逻。'),

 ('h2', '什么算作墙', 'murs'),
 ('ul', [
  '设为 **{N:Solide (ne bouge pas)}** 的对象、用画笔画出的实心布景，以及会阻挡的[多点区域](guide:zone-points)。',
  '不算墙：**{N:Décor (traversable)}**，以及勾选了 **{N:Capteur (détecte, sans choc)}** 的对象。',
  '设为 **{N:Tombe (gravité)}** 的箱子也不算墙：敌人会推开它。',
  '敌人会考虑自己的大小：大怪物过不了小缺口。',
 ]),
 ('tip', '游戏中门打开或关上，它的路线也会变：它会自己重新找路。'),

 ('h2', '如果不起作用', 'souci'),
 ('ul', [
  '**它卡在墙边**：看看节点是不是选了 **{N:Contourne les murs}**。',
  '**它不动**：通道可能对它来说太窄。把敌人缩小，或把走廊加宽。',
  '**它穿墙而过**：你的墙设成了 **{N:Décor (traversable)}**。请改为 **{N:Solide (ne bouge pas)}**。',
  '**我看不到 {N:Devant un mur}**：**{N:Départ vers}** 要设为 **{N:Haut}** 或 **{N:Bas}**，并且 **{N:Poursuit le héros (m)}** 里要有距离。',
  '**我的游戏是横版或 3D**：在那里敌人总是走直线。',
  '**敌人挤在一起**：它们会绕过墙壁，但不会互相避开。',
 ]),

 ('h2', '更进一步', 'plus'),
 ('p', '在 **{N:Exemples}** 里打开“地牢守卫”，关上门，看它们改走别的路。也可以读读[行为](guide:comportement#patrouille)和[绘制布景](guide:pinceau-2d)。'),
]
