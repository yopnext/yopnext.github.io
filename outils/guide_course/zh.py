TITRE = '在 YopNext 里做一场有对手的 3D 比赛'
MENU = '做一场比赛（3D）'
SOUS_TITRE = '教程 · 附截图'
DESCRIPTION = '一条赛道、会自己驾驶的对手、名次、圈数和终点：在 YopNext 里用几个节点做一场完整的 3D 比赛。'
DEPUIS = 'ℹ️ 适用于 YopNext，版本 318 起。截图为法语界面。'
PIED = 'YopNext · 做一场比赛（3D）'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', '你需要一辆可以驾驶的车：[汽车](guide:voiture)或[悬浮摩托](guide:vaisseau)。这篇教程加上比赛。'),
 ('img', 'course_1.jpg', '“沙漠摩托”里的名次、圈数、小地图和速度表'),

 ('h2', '1. 赛道', 'circuit'),
 ('ol', [
  '在赛道中间放一些小物体，比如**{N:Plaque}**：大约每 15 米一个，弯道里多放一个。',
  '给它们同一个标签，比如 `track`。',
  '取消勾选**{N:Visible}**：玩家看不到它们，但赛道照样有效。',
 ]),
 ('att', '要**按比赛的顺序**放：算数的是**{N:Objets de la scène}**列表里的顺序。第一个是起点线，至少要有 3 个。'),

 ('h2', '2. 对手', 'adversaires'),
 ('p', '再加一辆汽车或摩托，然后加上这两个节点：'),
 ('img', 'course/{langue}/rivale.png', '对手一圈又一圈地跑'),
 ('ul', [
  '它**真的在驾驶**：弯道前刹车，顺着起伏走，卡住了会回到赛道。',
  '**{N:Vitesse}**的单位是米每秒：22 = 大约 80 km/h。对玩家来说太强？把数字改小。',
  '多个对手：每个对手一个**{N:Suivre le parcours}**节点，速度稍有不同。',
 ]),

 ('h2', '3. 名次和圈数', 'place'),
 ('p', '绿色节点**{N:Course (3D)}**知道比赛的一切。这里，变量 `position` 跟着玩家的名次变化。用文字显示它：`{position}`。'),
 ('img', 'course/{langue}/place.png', '玩家的名次，每秒 5 次'),
 ('ul', [
  '**{N:Sa place}**：1 = 第一名。',
  '**{N:Son tour}**：当前圈数，出发时是 1。',
  '**{N:Ses tours finis}**：出发时是 0。',
  '**{N:Combien de concurrents}**：玩家也算在内。',
  '**{N:Distance à la piste (m)}**：用来知道玩家有没有跑出赛道。',
 ]),
 ('tip', '抄近路没有用：必须经过所有的点。在你的 HUD 场景里，再加上**{N:Mini-carte}**和**{N:Compteur de vitesse}**。'),

 ('h2', '4. 终点', 'arrivee'),
 ('p', '每次越过起点线，事件**{N:Quand un tour est fini}**就会触发。3 圈之后，比赛结束：'),
 ('img', 'course/{langue}/arrivee.png', '3 圈之后：显示一条消息，摩托停下'),
 ('p', '想知道玩家赢了没有，就看那一刻的**{N:Sa place}**。'),

 ('h2', '5. 玩家跑出赛道', 'piste'),
 ('p', '每秒检查一次玩家是不是离得太远。超过 20 米，就把它放回赛道：'),
 ('img', 'course/{langue}/piste.png', '在沙漠里迷路了？回到赛道'),

 ('h2', '如果不起作用', 'souci'),
 ('ul', [
  '**名次一直是 0**：至少要有一个对手使用**{N:Suivre le parcours}**，并设为**{N:Course (en boucle)}**或**{N:Course avec dépassements (en boucle)}**。',
  '**对手到处乱跑**：点的顺序不对。看看**{N:Objets de la scène}**列表。',
  '**对手抄弯道**：在弯道中间加一个点。',
 ]),

 ('h2', '更进一步', 'plus'),
 ('p', '在**{N:Exemples}**里打开“沙漠摩托”：3 圈对 3 个对手，有倒计时、加速冲刺和自己的按钮。全部用节点制作。也请看[3D 场景的摄像机](guide:camera-3d)和[引擎、灰尘和轮胎印](guide:objet#moteur)。'),
]
