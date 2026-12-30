"""Guide « terrain » (YopNext), langue : zh. Mise en forme : voir outils/generer_site.py."""
TITRE = "在 YopNext 中制作 3D 风景"
MENU = "3D 地形"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "山脉、河流、森林：在 YopNext 中用手指塑造、涂色、种植 3D 风景，然后在游戏里走上去。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 304 及以上版本。 截图为法语界面。"
PIED = "YopNext · 3D 地形"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "用这个工具，你可以用手指做出 3D 游戏的地面：山、谷、小路、森林、湖泊。也可以从现成的风景开始再修改。"),
 ('h2', "1 分钟做出第一个风景", 'ouvrir'),
 ('ol', [
  "打开一个 3D 场景，然后点 **{N:Outils}** → **{N:Terrain 3D...}**。",
  "在 **{N:Relief}** 标签里，从 **{N:Tout le terrain}** 下面的列表选一个样式：**{N:Collines}**、**{N:Montagnes}**、**{N:Vallée et rivière}**、**{N:Îles}**、**{N:Dunes}** 或 **{N:Falaises}**。",
  "点 **{N:Créer}**。风景出现，颜色已经涂好。",
 ]),
 ('img', 'terrain_1.jpg', "{N:Relief} 标签，样式为 {N:Montagnes}"),
 ('tip', "一根手指涂画，两根手指移动视角。**{N:Vue}** 按钮让你用一根手指转动视角，**{N:Dessus}** 从上方看全部。**↶** 撤销上一笔。"),
 ('h2', "塑造地面", 'relief'),
 ('p', "选一个工具，然后在地面上滑动手指。停留越久，效果越强："),
 ('ul', [
  "**{N:Monter}** 和 **{N:Creuser}**：山丘、坑。六个黄色圆圈改变画笔的形状。",
  "**{N:Aplatir}**：平坦的地方，用来放房子或道路。",
  "**{N:Lisser}**：让太陡的坡变缓。",
  "**{N:Bosses}**：高低不平、更自然的地面。",
  "**{N:Paliers}**：大台阶。",
  "**{N:Taille}** 和 **{N:Force}**：画笔的宽度和力度。",
 ]),
 ('p', "**{N:Plat}** 把一切恢复平坦，**{N:Tout lisser}** 让整个风景变柔和。**{N:Image → relief}** 用项目里的灰度图片生成地形：黑 = 低，白 = 高。"),
 ('tip', "放在地面上的物体会随地面升降。"),
 ('h2', "给地面涂色", 'peinture'),
 ('img', 'terrain_2.jpg', "{N:Peinture} 标签：用手指画出的一条土路"),
 ('p', "你有四个图层。点一个图层，在下面选它的图片（草、土、岩石、沙、雪……），然后涂画。"),
 ('ul', [
  "**{N:Couleurs automatiques}**：YopNext 根据高度和坡度自动涂色。你一动手涂，这个勾就会取消。",
  "**{N:Remplir}**：把所选图层铺满全部。",
  "**你自己的图片**：以 PNG 导入 Assets 的 **{N:Images}** 文件夹。它们排在 YopNext 的图片之后，用 ▶ 箭头翻页。",
 ]),
 ('h2', "种树和放石头", 'plantes'),
 ('img', 'terrain_3.jpg', "{N:Plantes} 标签：冷杉、树和石头混在一起"),
 ('ol', [
  "点你想种的东西。可以选多个，YopNext 会混合。",
  "点 **{N:Planter}**，然后在地面上滑动手指。**{N:Densité}** 改变疏密，**{N:Grandeur}** 改变大小。",
  "要去掉一些，点 **{N:Arracher}**，再从上面滑过。",
 ]),
 ('tip', "你导入的 3D 模型也在这里。最多 2 000 株。它们只是装饰：玩家会穿过去，节点也不能选中它们。想要能挡路的树，请放一个真正的物体。"),
 ('h2', "加水", 'eau'),
 ('img', 'terrain_4.jpg', "{N:Eau} 标签：小岛和泻湖"),
 ('p', "勾选 **{N:Eau}**：水会填满所有低于水位的地方。做湖就挖个坑，做河就挖一条长沟。"),
 ('ul', [
  "**{N:Hauteur}**：升高或降低水位。",
  "**{N:Lagon}**、**{N:Océan}**、**{N:Marais}**、**{N:Boue}**、**{N:Lave}**：现成的颜色。**{N:Autre...}**：任何你想要的颜色。",
  "**{N:Opacité}** 和 **{N:Vagues}**：能不能看到水底，以及水的波动。",
 ]),
 ('h2', "在游戏里", 'jeu'),
 ('img', 'terrain_6.jpg', "游戏中的风景"),
 ('p', "用叉号关闭工具，然后点 **{N:▶  Jouer}**：地形已经是实心的，什么都不用设置。"),
 ('ul', [
  "**{N:Personnage (joystick, saut)}** 能在坡上走，**{N:Tombe (gravité)}** 的物体会一直滚到底。",
  "放在地面上的普通装饰，被节点移动时也会顺着地形走。",
  "水不会挡路，也不会淹死人。想在玩家入水时触发什么，就在水里放一个 {N:Cube}，设为 **{N:Décor (traversable)}**、不透明度 0，再用节点 **{N:Quand se touchent}**。",
 ]),
 ('h2', "保存并重复使用风景", 'maps'),
 ('img', 'terrain_5.jpg', "{N:Réglages} 标签：地图名称、地形大小和视角"),
 ('p', "在 **{N:Réglages}** 里写个名字，点 **{N:Enregistrer}**：风景就存进 Assets 的 **{N:Maps 3D}** 文件夹。"),
 ('ul', [
  "**{N:Charger}**：把保存的地图放进打开的场景。这是一份副本：修改场景不会改变地图。",
  "**{N:Taille du terrain}**：边长 100、200 或 300 米。越大，地形细节越少。",
  "**{N:Partager}**（在 Assets 里）：把地图发给别人，对方用 **{N:Importer...}** 打开。",
 ]),
 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**工具打不开**：它需要 3D 场景。",
  "**游戏卡顿**：少种一些，并在 **{N:Réglages}** 里取消 **{N:Ombres des plantes}**。",
  "**物体埋在地下或悬空**：选中它，修改位置 **Y**（高度）。",
  "**手指在移动视角而不是涂画**：**{N:Vue}** 按钮开着，点它一下。",
 ]),
 ('h2', "更多内容", 'plus'),
 ('p', "另请阅读[用网格搭建](guide:grille)、[3D 场景的摄像机](guide:camera-3d)和[做一辆汽车](guide:voiture)：汽车在山丘上开起来很棒。"),
]
