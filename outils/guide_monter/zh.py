TITRE = '在 YopNext 里上车和下车'
MENU = '上车和下车（3D）'
SOUS_TITRE = '教程 · 附截图'
DESCRIPTION = '在 YopNext 里，角色步行，坐进汽车或骑上悬浮摩托，驾驶，然后再下来。包括要勾选的选项、可见的驾驶者、按钮和节点。'
DEPUIS = 'ℹ️ 适用于 YopNext，版本 319 起。截图为法语界面。'
PIED = 'YopNext · 上车和下车（3D）'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', '不用任何节点', 'simple'),
 ('ol', [
  '在 3D 场景里点**{N:+ Ajouter...}**，放一个**{N:Chevalier animé}**，再放一辆**{N:Voiture}**或**{N:Moto volante}**。',
  '选中载具。在**{N:Réglages}**的**{N:Comportement}**部分，点**{N:Réglages...}**。',
  '勾选**{N:On peut monter dedans}**。',
  '点**{N:▶  Jouer}**。让角色走到载具旁边：**{N:Monter (véhicule)|Monter}**按钮会出现。驾驶时，它变成**{N:Descendre (véhicule)|Descendre}**。',
 ]),
 ('img', 'monter_1.jpg', '在卡车旁边：出现{N:Monter (véhicule)|Monter}按钮'),
 ('p', '按钮和镜头会自动从角色切换到载具。里面没有人时，它停在原地，发动机关闭。电脑上：E 键。'),

 ('h2', '看到驾驶者', 'conducteur'),
 ('p', '**{N:Conducteur}**设置有**{N:Caché}**（角色消失在载具里）和**{N:Visible}**（能看到角色坐在上面，适合摩托或卡丁车）。'),
 ('img', 'monter_2.jpg', '{N:Conducteur}：{N:Visible}。骑士坐在摩托上'),
 ('ul', [
  '**{N:Hauteur siège (m)}**：让角色在座位上高一点或低一点。',
  '**{N:Siège avant (m)}**：让角色往前移，用负数则往后移。',
 ]),
 ('tip', '如果角色的 3D 模型有名称以 `Sit` 开头的动画，角色就会坐下。自带的骑士有这样的动画。否则角色会站着。'),

 ('h2', '你自己的按钮', 'bouton'),
 ('p', "在 HUD 场景里加一个**{N:Bouton d'action}**，并在**{N:Ce bouton fait}**里选**{N:Monter / descendre (véhicule)|Monter / descendre}**。它会代替自带的按钮。"),
 ('p', '其他按钮只在有用时显示：驾驶时显示踏板，步行时显示跳跃。'),

 ('h2', '用节点', 'noeuds'),
 ('p', '**{N:Quand on monte / descend (3D)}**节点会在这一刻启动你想要的内容：一条消息、一个声音、一段音乐。'),
 ('img', 'monter/{langue}/monte.png', '角色上车时显示一条消息'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**：先选载具，再选**{N:On monte}**或**{N:On descend}**。',
  "**{N:Monter / descendre (3D)}**：让角色上车或下车。**{N:L'un ou l'autre}**：在车里就下车，否则上车。",
  '**{N:Si est dans un véhicule (3D)}**：两个出口，是和否。例子：守卫不攻击坐在车里的玩家。',
 ]),
 ('p', '用**{N:Monter (de loin)}**，角色就算在场景另一头也能上车。例子：点一下汽车就上车。'),
 ('img', 'monter/{langue}/toucher.png', '点一下汽车就能上车'),

 ('h2', '如果不起作用', 'souci'),
 ('ul', [
  '**没有按钮**：再走近一点，并检查是否已经勾选。',
  '**还是没有按钮**：角色必须设为**{N:Personnage (joystick, saut)}**，而且**{N:Commandes}**不能是**{N:Aucune}**。',
  '**汽车自己开走了**：没有勾选**{N:On peut monter dedans}**。',
  '**停着的摩托上还有骑手**：它来自旧版本。在**{N:Assets}**里删除它的文件，再重新添加。',
  '**2D 里没有这些**：载具只存在于 3D 场景。',
 ]),

 ('h2', '更进一步', 'plus'),
 ('p', '在**{N:Exemples}**里打开“上车和下车”：一个骑士、一辆卡车和一辆悬浮摩托。另请阅读[做一辆汽车](guide:voiture)和[做一辆悬浮摩托](guide:vaisseau)。'),
]
