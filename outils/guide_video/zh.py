"""Guide « video » (YopNext), langue : zh. Mise en forme : voir outils/generer_site.py."""
TITRE = "用 YopNext 在游戏里放视频"
MENU = "视频"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "片头、过场动画或电视屏幕：把视频导入 YopNext，放进场景，再用节点控制。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 304 及以上版本。 截图为法语界面。"
PIED = "YopNext · 视频"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "菜单前的片头、两关之间的电影场景、背景里的电视：把视频像图片一样放进 2D 场景，由节点来控制。"),
 ('h2', "导入并放置视频", 'importer'),
 ('ol', [
  "点 **{N:Outils}** → **{N:Assets...}**，再点文件夹 **{N:Vidéos}**。",
  "点 **{N:Importer...}** 选择文件：MP4 或 WebM，最大 50 MB。",
  "点视频，再点 **{N:Placer}**：它会进入打开的 2D 场景。用控制点把它放大。",
 ]),
 ('h2', "设置", 'regler'),
 ('img', 'video_1.jpg', "在 {N:Réglages} 的 {N:Apparence} 部分：视频的设置"),
 ('ul', [
  "**{N:Vidéo}**：要播放的文件。",
  "**{N:Jouer au démarrage}**：{N:Oui} = 场景开始时自动播放。{N:Non} = 等待节点。",
  "**{N:En boucle}**：不停地重新播放。适合电视或动态背景。",
  "**{N:Volume (%)}**：0 = 没有声音。",
 ]),
 ('tip', "在编辑器里你会看到带 ▶ 的深色屏幕：这很正常，视频只在游戏里播放。它保持自己的比例：如果物体比例不同，会出现黑边。"),
 ('h2', "先片头，再游戏", 'intro'),
 ('p', "做一个只有视频的场景，大到填满黄色框。**{N:Jouer au démarrage}** 保持 {N:Oui}，**{N:En boucle}** 保持 {N:Non}。结束时切换场景："),
 ('img', 'video/{langue}/intro.png', "视频结束，游戏开始"),
 ('p', "想想已经看过的人：加一个小小的“跳过”按钮。"),
 ('img', 'video/{langue}/passer.png', "跳过片头的按钮"),
 ('img', 'video_2.jpg', "在游戏里：视频填满屏幕"),
 ('h2', "用节点控制视频", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "一个按钮播放，一个按钮暂停"),
 ('ul', [
  "**{N:Jouer la vidéo}**：{N:Là où elle en était}，或 {N:Depuis le début}。",
  "**{N:Mettre la vidéo en pause}**：画面留着，声音停止。",
  "**{N:Arrêter la vidéo}**：暂停并回到开头。",
  "**{N:Quand la vidéo est finie}**：启动后面的内容。循环播放的视频永远不会结束。",
 ]),
 ('h2', "须知", 'savoir'),
 ('ul', [
  "视频放在 2D 场景里。要在 3D 游戏中显示，请放进 [HUD](guide:interface#hud)。",
  "在 Android 和网页游戏中可用。**在电脑（Windows）上还不能播放。**",
  "最多同时播放四个视频。",
  "视频有多大，游戏就会增加多大。1280 × 720 完全够用。",
 ]),
 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**屏幕一直是黑的**：设备读不了这个文件。把它转换成 MP4（H.264），1280 × 720。",
  "**文件被拒绝**：超过 50 MB，或者既不是 MP4 也不是 WebM。.mov 或 .avi 需要转换。",
  "**网页游戏没有声音**：浏览器要等玩家第一次触摸屏幕。",
  "**结束时没有反应**：**{N:En boucle}** 设成了 {N:Oui}。",
 ]),
 ('h2', "更多内容", 'plus'),
 ('p', "在 **{N:Exemples}** 中打开“视频测试”：四个按钮演示每个节点。另请阅读[Novel 模式](guide:novel)，在两段视频之间讲故事。"),
]
