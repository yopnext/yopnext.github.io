"""Guide « Zone à plusieurs points » (YopNext), langue zh. Mise en forme : voir outils/generer_site.py."""
TITRE = '画一个多点区域'
MENU = '多点区域'
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = '在 YopNext 里用手指画出看不见的墙、湖岸或关卡的边界：禁止进入、禁止离开，或只是检测。还有一个按钮能显示场景里所有会阻挡的东西。'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 307 及以上版本。"
PIED = 'YopNext · 多点区域'
BLOCS = [
 ('h2', '它有什么用', 'but'),
 ('p', '看不见的墙、湖岸、悬崖、整个关卡的边界：**多点区域**用手指直接画在场景里，想要什么形状都行。游戏时它是看不见的。'),
 ('h2', '1. 画出区域', 'dessiner'),
 ('ol', ['在 2D 场景中点 **{N:+ Ajouter...}**，再点 **{N:Zone à plusieurs points}**。', '屏幕中间会出现一个有 4 个点的矩形：拖动它的点，做出你想要的形状。', '想从零开始？点 **{N:Tout effacer}**，再点场景：每点一次放一个点，点第一个点就闭合轮廓。']),
 ('img', 'zone_points_0.jpg', '区域一开始是矩形：只要移动它的点'),
 ('tip', '用两根手指可以移动视图，不会放点。'),
 ('h2', '2. 选择它的作用', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}**（红色）：谁也进不去。适合墙、石头、湖。", '**{N:Interdit de sortir}**（蓝色）：里面的东西出不去。适合关卡或竞技场的边界。', '**{N:Ne bloque pas}**（绿色）：可以穿过，但它知道什么时候被碰到。']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}：阴影在不能去的那一侧'),
 ('h2', '3. 修改形状', 'changer'),
 ('ul', ['拖动一个点来移动它。', '拖动小小的 **+**，在那里加一个点。', '点一个点（它会变白），再点 **{N:Enlever le point}**。', '弄错了？用屏幕上方的 **↶** 和 **↷** 箭头。', '**{N:Fini}** 收起区域。想再改：点它，然后在 **{N:Réglages}** 窗口里点 **{N:Modifier les points...}**。']),
 ('img', 'zone_points_2.jpg', '小 + 号用来加点；白色的点是刚刚碰过的'),
 ('att', '如果轮廓自己交叉了，YopNext 会用橙色提醒：只要还交叉，区域就不会阻挡任何东西。'),
 ('h2', '4. 被碰到时做出反应', 'noeuds'),
 ('p', '**{N:Quand se touchent}** 节点对三种都有效：选择你的主角和区域。用 **{N:Interdit de sortir}** 时，主角碰到边缘就会触发。'),
 ('h2', '5. 查看什么在阻挡', 'voir'),
 ('p', '主角无缘无故停下了？在顶部栏点那个小砖墙按钮：所有会挡住角色的东西都会被红线圈出来，连看不见或透明的也一样。再点一次就关闭。'),
 ('img', 'zone_points_4.jpg', '红色：场景里所有实心的东西'),
 ('h2', '小提示', 'savoir'),
 ('ul', ['区域是列表里的一个物体：可以移动、放大、旋转、复制。', '要用手指选中它，点它的图形：内部，**{N:Interdit de sortir}** 则点边缘。', '只在 2D 场景中可用。']),
 ('h2', '更多内容', 'plus'),
 ('p', '如果只是一张图片的形状，请改为设置它的[接触区域](guide:zone)。移动方式见[行为](guide:comportement)。'),
]
