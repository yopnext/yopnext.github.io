"""Guide « Parcours » (YopNext), langue zh. Mise en forme : voir outils/generer_site.py."""
TITRE = '画出敌人的路线'
MENU = '创建路线'
SOUS_TITRE = '教程 · 附截图'
DESCRIPTION = '在 YopNext 里用手指画出敌人、汽车或守卫走的路线：转弯、岔路、停顿。其余的交给“沿路线移动”节点。'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ 适用于 YopNext 309 及以上版本。'
PIED = 'YopNext · 创建路线'
BLOCS = [
 ('h2', '有什么用', 'but'),
 ('p', '怪物走向你的城堡，守卫来回巡逻，火车在轨道上行驶：用手指在场景里画一条**路线**，对象就会自己沿着它走。游戏中看不见它。'),
 ('h2', '1. 画路线', 'dessiner'),
 ('ol', ['在 2D 场景里点 **{N:+ Ajouter...}**，再点 **{N:Créer un parcours}**。', '已经有一条 3 个点的路线。点一下场景：它会延伸到你的手指处。', '拖动点可以移动它，拖动小小的 **+** 可以在中间加一个点。']),
 ('img', 'parcours_1.jpg', '路线一开始有 3 个点：绿色是起点，红色是终点'),
 ('h2', '2. 做一个岔路', 'carrefour'),
 ('ol', ['点路线上的一个点：旁边会出现**蓝色箭头**。', '把箭头拖到空白处：多出第二个出口。拖到另一个点：就和它连上。', '这个点变成菱形，窗口会问怎样选择出口。']),
 ('ul', ['**{N:Au hasard}**：用 − 和 + 调整每个出口的概率。', '**{N:Chacun son tour}**：第一个走出口 1，下一个走出口 2，依此类推。', '**{N:Selon une variable}**：变量是 1 就走出口 1，是 2 就走出口 2。做铁路道岔很方便。']),
 ('img', 'parcours_2.jpg', '有两个出口的岔路：菱形是选中的点'),
 ('h2', '3. 调整路线', 'regler'),
 ('ul', ['**{N:Attendre ici}**：对象在这个点停几秒。', '**{N:Départ ici}**：路线从这个点开始。', '**{N:Enlever le point}**：它两边的点会连起来。', '**{N:Virages arrondis}**：平滑地转弯，不会突然转向。', '**{N:Voir passer}**：小圆点沿路线走一遍，不用启动游戏。', '**{N:Fini}** 收起路线。想再修改：点它，然后在 **{N:Réglages}** 窗口里点 **{N:Modifier le parcours...}**。']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**，使用圆滑转弯'),
 ('h2', '4. 让对象沿着它走', 'suivre'),
 ('ol', ['在节点里，把 **{N:Suivre le parcours}** 接在你想要的事件后面。', '选对象，再选路线：场景里的第一条已经选好了。', '启动游戏：对象会站到起点，然后出发。']),
 ('ul', ['到头时：**{N:Une fois}** 停下，**{N:En boucle}** 重新开始，**{N:Aller-retour}** 原路返回。', '有好几个时：**{N:En file}**，并排的 **{N:Chacun sa voie}**，或者有快有慢时用 **{N:Ils se dépassent}**。', '它的图像：向左走时 **{N:Image retournée}**，俯视的汽车用 **{N:Image qui tourne}**。']),
 ('img', 'parcours_4.jpg', '节点：对象、路线、到头后做什么、速度'),
 ('h2', '5. 到达时', 'arrivee'),
 ('p', '每次到达都会触发 **{N:Quand arrive au bout du chemin}** 节点：比如减一条命，再销毁敌人。想做一波怪物，用 **{N:Faire apparaître}** 创建副本，再让每个副本沿路线走。'),
 ('h2', '6. 用在另一个场景', 'autre-scene'),
 ('p', '**{N:Fini}** 也会把路线保存到项目文件里：**{N:Assets...}**，文件夹 **{N:Parcours}**。在那里可以重命名、复制或删除它。'),
 ('ul', ['打开另一个场景，再打开 **{N:Assets...}**，文件夹 **{N:Parcours}**：选中它，点 **{N:Placer}**。', '放进去的是一个**副本**：修改它不会改变第一个场景的路线。', '如果这条路线就在打开的场景里，**{N:Modifier}** 会重新打开绘制。']),
 ('img', 'parcours_5.jpg', '路线文件夹，每条路线都有一张小图'),
 ('h2', '小提示', 'savoir'),
 ('ul', ['回到起点的路线会一直绕圈：没有终点。', '**{N:Course (en boucle)}** 适用于没有岔路的环形路线。', '路线是列表里的一个对象：可以移动、放大或复制。', '只用于 2D 场景。在 3D 里请用 **{N:Étapes par tag}**：带同一标签的对象就是路线点。']),
 ('h2', '继续了解', 'plus'),
 ('p', '想挡住角色：[多点区域](guide:zone-points)。其他移动方式：[行为](guide:comportement)。'),
]
