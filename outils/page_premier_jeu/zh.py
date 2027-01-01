"""Page pour débutants « Créer un jeu Android sans programmer », langue : zh (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "不用编程制作安卓游戏：一步一步做出你的第一个游戏"
MENU = "制作你的第一个安卓游戏"
SOUS_TITRE = "新手教程 · 无需任何基础 · 免费"
DESCRIPTION = "不写代码，直接在平板或手机上做出一个真正的安卓小游戏：会跑会跳的主角、金币、分数，最后得到你自己的 APK。"
DEPUIS = "我们使用 **YopNext**，一款免费的游戏引擎，可安装在 Android（8 或更高版本）或 Windows 电脑上。[下载 YopNext](accueil:essai)"
PIED = "YopNext · 制作你的第一个游戏"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "你将要做的游戏：小精灵奔跑、跳跃，捡起 3 枚金币"),
 ("p", "是的，**不会编程**也能做安卓游戏，甚至**不需要电脑**。在 YopNext 里，你先把对象放进场景，再连接一张张小卡片，也就是**节点**，来说明会发生什么：“小精灵碰到金币时，金币消失”。"),
 ("p", "读完这一页，你就会有一个完整的小游戏，可以装到手机上，也可以送给朋友。"),

 ("h2", "1. 创建项目", "projet"),
 ("ol", [
  "用[下载按钮](accueil:essai)安装 YopNext，然后打开它。",
  "点 **{N:+ Créer un projet...}**，写下游戏的名字。",
  "保持 **2D** 和 **{N:Paysage (couché)}**，然后点 **{N:Créer}**。",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "一个新的 2D 项目"),
 ("p", "**黄色边框**就是玩家会看到的范围。你的作品会自动保存。"),

 ("h2", "2. 放置地面", "sol"),
 ("ol", [
  "点 **{N:+ Ajouter...}**，再点 **{N:Formes de base}**、**{N:Carré}** 和 **{N:Ajouter}**。",
  "在右侧的 **{N:Réglages}** 里，点 **{N:Largeur, hauteur}** 旁边的小**锁链**把它关掉：这样宽度和高度就能分别设置。",
  "填入这些数字：X = `0`，Y = `-4`，宽度 = `16`，高度 = `1`。",
  "在 **{N:Réglages}** 里往下滑一点，点 **{N:Couleur}**，选一个绿色。",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "地面铺满黄色边框的底部"),
 ("tip", "正方形本来就是 **{N:Solide (ne bouge pas)}**：主角可以在上面走。距离的单位是米，0, 0 点在边框正中间。"),

 ("h2", "3. 添加主角", "heros"),
 ("ol", [
  "点 **{N:+ Ajouter...}**，再点 **{N:Formes de base}**、**{N:Image}** 和 **{N:Ajouter}**。底部会打开一条图片栏。",
  "在图片栏的菜单里选 **{N:Images fournies}**，点 **{N:Lutin}**，然后用叉号关闭图片栏。",
  "设置位置：X = `-5`，Y = `-2.9`。",
  "在 **{N:Réglages}** 里往下滑到 **{N:Comportement}**。点 **{N:Tombe (gravité)}**，选择 **{N:Personnage de plateforme}**。",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "只选一次，小精灵就会跑会跳了"),
 ("p", "点右上角的 **{N:▶  Jouer}**。**<**、**>** 和 **{N:Saut}** 按钮已经在那里了：你的小精灵能跑能跳！点 **{N:Arrêter}** 返回。"),
 ("tip", "有自己画的图？在同一个菜单里选 **{N:Mes images}**。"),

 ("h2", "4. 添加三枚金币", "pieces"),
 ("ol", [
  "用添加小精灵的方法，添加一枚 **{N:Pièce}**。",
  "在 **{N:Réglages}** 最上面的 **{N:Tag}** 框里写 `coin`。标签会告诉游戏：这个对象是金币。",
  "把宽度设为 `1`，再设置位置：X = `-1`，Y = `-2`。",
  "点 **{N:Dupliquer}**：复制品已经带有同样的标签。位置：X = `2`，Y = `-1.5`。这一枚要跳起来才能拿到。",
  "再点一次 **{N:Dupliquer}**：X = `5`，Y = `-2`。",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "三枚金币的标签相同：coin（第三枚被右侧窗口挡住了）"),

 ("h2", "5. 显示分数", "score"),
 ("p", "分数是游戏需要记住的一个数字。我们把它放进**变量**里：一个有名字的盒子。"),
 ("ol", [
  "在左侧点 **{N:Variables...}**，再点 **{N:+ Variable}**。",
  "名字写 `score`，其他都不用改，点 **{N:Valider}**。关闭窗口。",
  "点 **{N:+ Ajouter...}**，再点 **{N:Textes}**、**{N:Texte}** 和 **{N:Ajouter}**。把它放在上方：X = `0`，Y = `3.5`。",
  "在 **{N:Le texte}** 框里写 `分数：{score}`。",
 ]),
 ("tip", "游戏中，`{score}` 会自动变成数字。别忘了花括号 { }。"),

 ("h2", "6. 用 3 个节点捡金币", "noeuds"),
 ("p", "别人要在这里写代码，而你只需连接三张卡片。点顶部的 **{N:Nœuds}**。"),
 ("img", "premier_jeu/{langue}/5.jpg", "“小精灵碰到金币时，销毁金币，然后分数加 1”"),
 ("ol", [
  "点大大的 **+**，再点 **{N:Événements}** 里的 **{N:Quand touche un tag}**。在卡片上选 **{N:Lutin}**；点 **{N:Tag}** 框，再点列表里的 **coin**，然后用叉号关闭。",
  "把手指放在卡片右侧的小箭头上，向右拉出连线，在空白处松手。菜单会打开：选 **{N:Objets}**，再选 **{N:Détruire}**。两张卡片已经连好了！",
  "在 **{N:Détruire}** 上选 **{N:L'objet concerné}**：就是刚刚碰到的那枚金币。",
  "从 **{N:Détruire}** 拉出一条线：选 **{N:Variables}**，再选 **{N:Ajouter à variable}**。它已经会给 **score** 加 1。",
 ]),
 ("p", "点 **{N:▶  Jouer}**：金币消失，分数增加。"),

 ("h2", "7. 显示“你赢了！”", "gagne"),
 ("ol", [
  "从 **{N:Ajouter à variable}** 拉出一条线：选 **{N:Conditions}**，再选 **{N:Si variable}**。",
  "保持 **score** 和 **{N:est au moins}**，把 `0` 改成 `3`。",
  "从 **{N:oui}** 出口拉出一条线：选 **{N:Affichage et sons}**，再选 **{N:Afficher}**。在框里写 `你赢了！`。",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "如果分数至少为 3，就显示“你赢了！”"),

 ("h2", "8. 换上蓝天", "ciel"),
 ("p", "回到 **{N:Scène}**，点 **{N:Réglages de la scène...}**，打开 **{N:Ambiance}** 标签页，点 **{N:Fond pendant le jeu}** 旁边的 **{N:Changer}**。选一个蓝色。"),
 ("img", "premier_jeu/{langue}/8.jpg", "三枚金币：你赢了！"),

 ("h2", "9. 生成你的游戏 APK", "apk"),
 ("p", "**APK** 是在安卓上安装游戏的文件。YopNext 直接在你的平板或手机上生成它，不需要电脑。"),
 ("ol", [
  "点 **{N:Projet}**，再点 **{N:Publier le jeu (APK, page web)...}**",
  "检查游戏名字，点 **{N:Exporter le jeu en APK (Android)}**。选择保存文件的位置。",
  "打开这个文件来安装你的游戏。Android 会请求许可：对于不是来自 Play 商店的游戏，这很正常。",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "安卓用的 APK，或者在哪里都能打开的网页"),
 ("tip", "在电脑上制作？APK 需要在安卓设备上生成：[把项目从一台设备转到另一台](guide:pc#passer)。电脑可以生成 Windows 游戏（.exe）或网页。"),

 ("h2", "常见问题", "questions"),
 ("ul", [
  "**真的免费吗？**是的，YopNext 可免费下载，没有广告。",
  "**需要电脑吗？**不需要。整个教程都可以在平板或手机上用手指完成。",
  "**能做 3D 游戏吗？**可以，用的是同样的节点：一开始选 **3D**，不选 2D。",
  "**怎么把游戏给朋友？**把 APK 文件发给他：玩游戏不需要 YopNext。",
  "**能在 Google Play 上发布吗？**不能直接发布：Google Play 要求另一种格式 AAB，YopNext 目前还不能生成。你可以分享 APK 或网页。",
 ]),

 ("h2", "接下来呢？", "suite"),
 ("ul", [
  "加上敌人、生命、第二关或音乐：每个想法在[节点基础](guide:bases)里都有一张迷你卡片。",
  "用手指画出真正的场景：[绘制布景（2D）](guide:pinceau-2d)。",
  "调整小精灵的速度和跳跃：[对象的行为](guide:comportement)。",
  "打开一个现成的游戏，看看它是怎么做的：[主屏幕](guide:accueil)上的 **{N:Exemples}** 标签页。",
 ]),
]
