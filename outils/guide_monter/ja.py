TITRE = 'YopNextで乗り物に乗る・降りる'
MENU = '乗り物に乗る（3D）'
SOUS_TITRE = 'ガイド · スクリーンショット付き'
DESCRIPTION = 'YopNextで、キャラクターが歩き、車やホバーバイクに乗り、運転し、また降ります。チェックする項目、見える運転手、ボタン、ノードを説明します。'
DEPUIS = 'ℹ️ YopNext バージョン 319 以降。スクリーンショットはフランス語です。'
PIED = 'YopNext · 乗り物に乗る（3D）'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'ノードなしで', 'simple'),
 ('ol', [
  '3Dシーンで **{N:+ Ajouter...}** をタップし、**{N:Chevalier animé}** を置き、次に **{N:Voiture}** か **{N:Moto volante}** を置きます。',
  '乗り物を選びます。**{N:Réglages}** の **{N:Comportement}** で **{N:Réglages...}** をタップします。',
  '**{N:On peut monter dedans}** にチェックを入れます。',
  '**{N:▶  Jouer}** をタップします。キャラクターを乗り物に近づけると、**{N:Monter (véhicule)|Monter}** ボタンが出ます。運転中は **{N:Descendre (véhicule)|Descendre}** に変わります。',
 ]),
 ('img', 'monter_1.jpg', 'トラックのそば：{N:Monter (véhicule)|Monter} ボタンが出る'),
 ('p', 'ボタンとカメラは、キャラクターから乗り物へ自動で切り替わります。だれも乗っていない間は、エンジンを切って止まったまま待ちます。PCでは E キーです。'),

 ('h2', '運転手を見せる', 'conducteur'),
 ('p', '**{N:Conducteur}** では、**{N:Caché}**（キャラクターは乗り物の中に消える）か **{N:Visible}**（バイクやカート向けに、座った姿が見える）を選べます。'),
 ('img', 'monter_2.jpg', '{N:Conducteur}：{N:Visible}。騎士がバイクに座っている'),
 ('ul', [
  '**{N:Hauteur siège (m)}**：座席の上でキャラクターを上げたり下げたりします。',
  '**{N:Siège avant (m)}**：前へ動かします。マイナスの数なら後ろへ動きます。',
 ]),
 ('tip', '3Dモデルに、名前が `Sit` で始まるアニメーションがあれば、キャラクターは座ります。付属の騎士にはあります。なければ立ったままです。'),

 ('h2', '自分のボタン', 'bouton'),
 ('p', "HUDシーンに **{N:Bouton d'action}** を追加し、**{N:Ce bouton fait}** で **{N:Monter / descendre (véhicule)|Monter / descendre}** を選びます。付属のボタンの代わりになります。"),
 ('p', 'ほかのボタンは、使えるときだけ表示されます。運転中はペダル、歩いているときはジャンプです。'),

 ('h2', 'ノードで', 'noeuds'),
 ('p', '**{N:Quand on monte / descend (3D)}** ノードは、その瞬間に好きなことを始めます。メッセージ、効果音、音楽などです。'),
 ('img', 'monter/{langue}/monte.png', 'キャラクターが車に乗るとメッセージを出す'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**：乗り物を選び、**{N:On monte}** か **{N:On descend}** を選びます。',
  "**{N:Monter / descendre (3D)}**：キャラクターを乗せたり降ろしたりします。**{N:L'un ou l'autre}**：乗っていれば降り、そうでなければ乗ります。",
  '**{N:Si est dans un véhicule (3D)}**：「はい」と「いいえ」の2つの出口があります。例：見張りは車に乗ったプレイヤーを攻撃しない。',
 ]),
 ('p', '**{N:Monter (de loin)}** なら、シーンの反対側にいても乗れます。例：車をタップして乗る。'),
 ('img', 'monter/{langue}/toucher.png', '車をタップするだけで乗れる'),

 ('h2', 'うまくいかないとき', 'souci'),
 ('ul', [
  '**ボタンが出ない**：もっと近づいてください。チェックが入っているかも確かめてください。',
  '**それでも出ない**：キャラクターを **{N:Personnage (joystick, saut)}** にし、**{N:Commandes}** は **{N:Aucune}** 以外にします。',
  '**車が勝手に走る**：**{N:On peut monter dedans}** にチェックが入っていません。',
  '**止まっているバイクに人が残る**：古いバージョンのバイクです。**{N:Assets}** でファイルを削除し、もう一度追加してください。',
  '**2Dにはありません**：乗り物は3Dシーンだけのものです。',
 ]),

 ('h2', 'さらに先へ', 'plus'),
 ('p', '**{N:Exemples}** で「乗り物に乗る」を開いてください。騎士、トラック、ホバーバイクがあります。[車を作る](guide:voiture) と [ホバーバイクを作る](guide:vaisseau) も読んでください。'),
]
