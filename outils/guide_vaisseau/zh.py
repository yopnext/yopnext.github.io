TITRE = '在 YopNext 里做一辆可以驾驶的悬浮摩托'
MENU = '做一辆悬浮摩托（3D）'
SOUS_TITRE = '教程 · 附截图'
DESCRIPTION = '在 YopNext 里做一辆悬浮摩托或 3D 飞行器：它浮在地面上，顺着坡走，转弯时倾斜。包括操作、设置、加速冲刺和节点。'
DEPUIS = 'ℹ️ 适用于 YopNext，版本 318 起。截图为法语界面。'
PIED = 'YopNext · 做一辆悬浮摩托（3D）'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', '现成的摩托', 'prete'),
 ('ol', [
  '在 3D 场景里，点**{N:+ Ajouter...}**，再点**{N:Moto volante}**。',
  '点**{N:▶  Jouer}**。它**不用任何节点**就能悬浮，摄像机会跟着它。',
 ]),
 ('img', 'vaisseau_1.jpg', '游戏“沙漠摩托”，可以在{N:Exemples}里打开'),

 ('h2', '驾驶', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**：前进。**{N:Freiner}**：减速，但绝不会后退。',
  '**{N:Reculer}**：单独的按钮，用来脱困。',
  '**<** 和 **>**：转弯并倾斜。手指滑到按钮旁边也会继续转，直到你抬起手指。',
  '在电脑上：键盘方向键。',
 ]),
 ('p', '它会自己顺着坡走，绝不会翻车。太陡的悬崖会挡住它。'),

 ('h2', '设置', 'reglages'),
 ('p', '选中摩托。在**{N:Réglages}**的**{N:Comportement}**部分，点**{N:Réglages...}**。'),
 ('img', 'vaisseau_2.jpg', '运动方式{N:Vaisseau}和它的设置'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**：地面和摩托之间的距离。',
  '**{N:Penche (°)}**：转弯时倾斜多少。0 = 保持水平。',
  '**{N:Vitesse (km/h)}**、**{N:Accélération}**和**{N:Freins}**：数字越大，跑得越快、起步越猛、刹得越短。',
  '**{N:Adhérence (%)}**：数字越小，转弯时越会侧滑。',
 ]),
 ('tip', '**{N:Commandes}**和汽车一样：按钮、摇杆或倾斜设备。请看[做一辆汽车](guide:voiture#reglages)。'),

 ('h2', '用你自己的 3D 模型', 'modele'),
 ('p', '导入模型并放进场景。在**{N:Réglages}**的**{N:Comportement}**部分选择**{N:Vaisseau}**。摩托、飞船、飞毯都可以。'),

 ('h2', '加速冲刺', 'turbo'),
 ('p', '在赛道上放一个物体，比如箭头，给它标签 `turbo`。然后加上这两个节点：'),
 ('img', 'vaisseau/{langue}/turbo.png', '摩托碰到箭头：1.3 秒内多 45 km/h'),
 ('p', '节点**{N:Turbo (véhicule 3D)}**也能用在汽车上。刹车会中断效果。'),

 ('h2', '用节点控制摩托', 'commander'),
 ('p', '节点**{N:Commander le véhicule (3D)}**代替玩家驾驶。例子：摩托等 3 秒再出发。'),
 ('img', 'vaisseau/{langue}/depart.png', '静止起步，像真正的比赛一样'),
 ('ul', [
  "**{N:L'arrêter}**：它会刹车，不再听操作。**{N:Laisser conduire}**：玩家重新驾驶。",
  '**{N:Accélérer}**、**{N:Freiner}**、**{N:Reculer}**：用于电影场景或你自己做的车手。',
  '**{N:Tourner à gauche}**、**{N:Tourner à droite}**、**{N:Aller tout droit}**：只管方向。',
  '**{N:Remettre sur la piste}**：放回赛道中间，静止，方向正确。',
 ]),
 ('att', '命令一直有效，直到**{N:Laisser conduire}**。如果玩家没法再驾驶，缺的就是这个节点。'),
 ('p', '角色也可以骑上摩托和下来（版本 319）：阅读[上车和下车](guide:monter)。'),

 ('h2', '如果不起作用', 'souci'),
 ('ul', [
  '**列表里没有{N:Vaisseau}**：它只在 3D 场景里才有。',
  '**一加速就往后退**：你的模型车头朝反了。在 3D 软件里把它转过来，或者换一个模型。',
  '**它穿过了墙**：把墙设为**{N:Solide (ne bouge pas)}**。',
  '**加速冲刺没有反应**：物体的标签和节点里的标签必须写得一样。',
 ]),

 ('h2', '更进一步', 'plus'),
 ('p', '加上对手：[做一场比赛](guide:course)。画你自己的按钮，贴到屏幕边缘：[按钮和界面](guide:interface#hud)。画出沙漠：[3D 地形](guide:terrain)。'),
]
