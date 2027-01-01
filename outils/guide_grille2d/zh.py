"""Guide « La grille aimantée (2D) » (YopNext), langue : zh. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext 的 2D 吸附网格"
MENU = "吸附网格（2D）"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "在 YopNext 的 2D 场景上显示网格：平台、陷阱和布景会边对边吸附到格子上，没有空隙。大小、颜色和起点都能调整。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 310 及以上版本。"
PIED = "YopNext · 吸附网格（2D）"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "在 2D 场景里，吸附网格帮你把对象摆正、边对边放好：平台、地面、陷阱、箱子。游戏运行时不会显示。"),

 ('h2', "打开网格", 'allumer'),
 ('img', 'grille2d_1.jpg', "网格已打开，窗口也在：网格按钮是蓝色的"),
 ('ol', [
  "打开一个 2D 场景，点上方 **{N:Déplacer}** 旁边的网格按钮。它变成蓝色，窗口随之打开。",
  "点一个对象来选中它。窗口会显示它占几格。",
  "拖动它：它会吸附到最近的格子。",
 ]),
 ('tip', "打开网格不会移动任何东西。叉号只关闭窗口，网格仍然开着：点网格按钮可以重新看到窗口，再点一次就关闭网格。"),

 ('h2', "摆放、复制、放大", 'poser'),
 ('ul', [
  "**拖动**：对象将要落下的位置显示为蓝色。它的底部总是落在线上：小箱子也会真正碰到地面。",
  "**{N:Dupliquer}**：副本紧挨着放在第一个空位。",
  "**拉手柄**：这条边停在线上，对面的边不动。",
  "**添加对象**：它一出现就在格子里。",
 ]),
 ('img', 'grille2d_2.jpg', "拖动时，格子是蓝色的"),
 ('img', 'grille2d_3.jpg', "复制了两次的平台：没有空隙"),

 ('h2', "选择格子大小", 'taille'),
 ('ul', [
  "点 **−** 和 **+**，或在 **{N:Cases (px)}** 里输入数字。100 像素是 1 米：这时游戏画面是 16 × 9 格。",
  "**{N:Comme l'objet}**：格子变成所选对象的大小。",
  "**{N:Coller l'objet}**：把所选对象放进最近的格子。适合已经开始制作的关卡。",
  "**{N:Voir}** 和 **{N:Aimanter}** 是分开的：可以只看网格而不吸附。",
 ]),
 ('tip', "想用手指填满整个关卡，请看 [绘制布景（2D）](guide:pinceau-2d)。"),

 ('h2', "其他设置", 'reglages'),
 ('img', 'grille2d_4.jpg', "点 {N:Plus...} 查看全部"),
 ('ul', [
  "**{N:Cases carrées}**：关掉它，就能分别设置宽和高。",
  "**{N:Couleur}**、**{N:Visibilité}** 和 **{N:Épaisseur}**：让网格在你的布景上看得清楚。",
  "**{N:Devant les objets}** 或 **{N:Derrière les objets}**：网格画在哪里。",
  "**{N:Au centre}**：场景中央是一个格子，和节点 **{N:Placer sur la case}** 的格子一样。**{N:À l'objet}**：网格从所选对象开始。",
  "**{N:Le dessin}**：图片周围的空白不计算。**{N:Toute l'image}**：计算在内。",
 ]),

 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**对象超出了格子**：它的大小不是整数格。拉一下手柄，或点 **{N:Comme l'objet}**。",
  "**两张图片之间有空隙**：在 **{N:Plus...}** 里选 **{N:Le dessin}**。",
  "**放大时只有一边对齐**：对象保持比例。关掉 **{N:Largeur, hauteur}** 旁边的链条。",
  "**手柄不吸附**：对象是斜着旋转的。",
 ]),
 ('p', "在 3D 里，网格还有楼层、画笔和矩形：请看 [用网格搭建（3D）](guide:grille)。"),
]
