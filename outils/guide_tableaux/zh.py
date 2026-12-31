"""Guide « tableaux » (YopNext), langue : zh. Mise en forme : voir outils/generer_site.py."""
TITRE = "YopNext 中的数据表格"
MENU = "数据表格"
SOUS_TITRE = "教程 · 附截图"
DESCRIPTION = "把怪物、武器或商店价格整理进表格，再用 YopNext 的节点在游戏中使用。"
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ 适用于 YopNext 304 及以上版本。 截图为法语界面。"
PIED = "YopNext · 数据表格"
BLOCS = [
 ('h2', "有什么用", 'but'),
 ('p', "表格把信息整理好：每个怪物一行，每个特征一列（生命、攻击……）。你只在一个地方改数字，整个游戏都会跟着变。做敌人、武器、商店或问答都很方便。"),
 ('img', 'tableaux_1.jpg', "YopNext 的“怪物”示例：5 个怪物，7 列"),
 ('h2', "创建表格", 'creer'),
 ('ol', [
  "点 **{N:Outils}** → **{N:Tableaux de données...}**，再点 **{N:+ Nouveau tableau}**。想练习的话，点 **{N:Créer l'exemple « Monstres »}**。",
  "点右上角的 **+** 添加一列。给它名字和类型：**{N:Texte}**、**{N:Nombre}** 或 **{N:Oui / Non}**。",
  "每个怪物或物品都点一次下方的 **{N:+ Ajouter une ligne}**。",
  "点一个格子在里面写，全部填好后点 **{N:Terminé}**。",
 ]),
 ('img', 'tableaux_2.jpg', "点列名：可以改名字和类型，或删除这一列"),
 ('tip', "点行名可以复制、上移、下移或删除这一行。"),
 ('h2', "给怪物它的数值", 'remplir'),
 ('p', "最简单的方法：一个节点一次填好物体的所有变量。"),
 ('ol', [
  "选中怪物，给它一些**与列同名**的物体变量：“life”、“attack”。详见[变量](guide:variables)。",
  "放上节点 **{N:Remplir depuis le tableau}**：选择怪物和表格，写上行名。",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "怪物得到 Orc 的生命和攻击：30 和 6"),
 ('tip', "大小写和重音符号不影响：“Life”列会填入“life”变量。"),
 ('h2', "随机怪物", 'hasard'),
 ('p', "行除了名字也接受编号：1 是第一行。点 **{N:Ligne}** 的绿色菱形，接上 **{N:Nombre au hasard}**。"),
 ('img', 'tableaux/{langue}/hasard.png', "表格有 3 行时：1 到 3 的数字"),
 ('h2', "只读一个格子", 'lire'),
 ('p', "绿色节点 **{N:Case du tableau}** 给出一个格子：写上行和列。它可以接到其他节点的任何输入框。"),
 ('img', 'tableaux/{langue}/lire.png', "变量“price”得到剑的价格：50"),
 ('h2', "显示整个表格：商店", 'liste'),
 ('p', "节点 **{N:Pour chaque ligne}** 对每一行重复同样的事。你需要表格“Shop”（Name、price），以及一个名为“row”、放在屏幕外的 {N:Texte} 物体：它是模板。"),
 ('img', 'tableaux_3.jpg', "游戏中的结果：每件商品一行文字"),
 ('img', 'tableaux/{langue}/boutique.png', "完整做法"),
 ('ol', [
  "**{N:Pour chaque ligne}**：上面的出口每件商品运行一次。",
  "**{N:Créer une copie à}**：文字的副本。**{N:Numéro en cours}** × -1 让它每次低 1 米。",
  "对 **{N:L'objet concerné}**（副本）使用 **{N:Modifier le texte}**：**{N:Élément en cours}** 给出行名“Sword”。",
  "**{N:Ajouter au texte}**：**{N:Case du tableau}** 加上价格。",
 ]),
 ('tip', "在表格里加一件商品：不用动节点，它就出现在商店里。"),
 ('h2', "如果不起作用", 'souci'),
 ('ul', [
  "**怪物还是旧数值**：变量名和列名不同，或者那是游戏变量。必须是**物体的**变量。",
  "**没有反应，或是空的**：行名和表格里写的不一样。注意空格。",
  "**所有文字都在同一个位置**：把计算接到 **Y**，不是 X。",
  "**我想在游戏中改变一个格子**：游戏进行时表格不会变。把数值复制到变量，再改变量。",
 ]),
 ('h2', "更多内容", 'plus'),
 ('p', "在 **{N:Exemples}** 中打开“怪物图鉴”：五个怪物从表格里生成，带着自己的颜色、大小和叫声。另请阅读[变量](guide:variables)。"),
]
