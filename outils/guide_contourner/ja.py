TITRE = 'YopNext で壁を回り込む敵を作る'
MENU = '壁を回り込む敵（2D）'
SOUS_TITRE = 'ガイド · スクリーンショット付き'
DESCRIPTION = 'YopNext では、敵が主人公までの道を自分で見つけます。壁を回り込み、開いたドアを通ります。ノードは1つだけ。パトロールならノードもいりません。'
DEPUIS = 'ℹ️ YopNext バージョン 320 以降。スクリーンショットはフランス語です。'
PIED = 'YopNext · 壁を回り込む敵（2D）'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', '上から見たダンジョンや迷路で、敵は自分で道を探します。マスも点も置く必要はありません。敵があなたの壁を見て動きます。'),
 ('img', 'contourner_1.jpg', '赤は壁を回り込んで、青い主人公に近づきました。灰色はまっすぐ進むので、壁で止まっています'),

 ('h2', 'ノードを使う', 'noeud'),
 ('ol', [
  '主人公を置いて **{N:Personnage vu de dessus}** にします。壁は **{N:Solide (ne bouge pas)}** にします。',
  '敵を置いて、同じく **{N:Personnage vu de dessus}** にし、**{N:Commandes}** を **{N:Aucune}** にします。',
  'ノードの画面で **{N:Au démarrage}** を **{N:Poursuivre}** につなぎます。先に敵、次に主人公を選びます。',
  '**{N:▶  Jouer}** をタップして壁の後ろに隠れましょう。敵が回り込んできます。',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'ノードは2つで十分です'),
 ('ul', [
  '**{N:Contourne les murs}** か **{N:Va tout droit}**：新しいノードは回り込みます。前に作ったプロジェクトは変わりません。選び直すまで、まっすぐ進みます。',
  "**{N:Sans passage : s'approche}**：どこもふさがっているときは、主人公にできるだけ近づきます。",
  '**{N:Sans passage : attend}**：どこもふさがっているときは、止まります。道が開くと、また動き出します。',
 ]),

 ('h2', 'ノードなしで見回りをする見張り', 'patrouille'),
 ('ol', [
  '見張りを **{N:Patrouille}** にして、**{N:Réglages...}** をタップします。',
  '**{N:Départ vers}** を **{N:Haut}** か **{N:Bas}** にします。これで、どの向きにも動けます。',
  '**{N:Poursuit le héros (m)}** に距離を書きます。たとえば `5`。',
  "設定が2つ出ます。**{N:Devant un mur}**（**{N:Contourne}** を選ぶ）と **{N:Sans passage}**（{N:S'approche} か {N:Attend}）です。",
 ]),
 ('img', 'contourner_2.jpg', 'パトロールと2つの設定：{N:Devant un mur} と {N:Sans passage}'),
 ('p', '主人公が遠くに行くと、見張りは壁を回り込んで元の場所に戻り、見回りを続けます。'),

 ('h2', '壁になるもの', 'murs'),
 ('ul', [
  '**{N:Solide (ne bouge pas)}** のオブジェクト、ブラシで描いたかたい背景、通れない[複数の点のゾーン](guide:zone-points)。',
  '壁にならないもの：**{N:Décor (traversable)}** と、**{N:Capteur (détecte, sans choc)}** にチェックを入れたオブジェクト。',
  '**{N:Tombe (gravité)}** の箱も壁ではありません。敵が押して動かします。',
  '敵は自分の大きさを考えます。大きなモンスターは小さなすき間を通れません。',
 ]),
 ('tip', 'ゲーム中にドアが開いたり閉まったりすると、道が変わります。敵は自分で道を探し直します。'),

 ('h2', 'うまくいかないとき', 'souci'),
 ('ul', [
  '**壁にくっついたまま**：ノードが **{N:Contourne les murs}** になっているか確かめましょう。',
  '**動かない**：通り道がせますぎるのかもしれません。敵を小さくするか、通路を広げましょう。',
  '**壁を通り抜ける**：壁が **{N:Décor (traversable)}** になっています。**{N:Solide (ne bouge pas)}** にしましょう。',
  '**{N:Devant un mur} が見えない**：**{N:Départ vers}** を **{N:Haut}** か **{N:Bas}** にして、**{N:Poursuit le héros (m)}** に距離を書きます。',
  '**横から見たゲームや 3D の場合**：敵はいつもまっすぐ進みます。',
  '**敵どうしが重なる**：壁は回り込みますが、敵どうしはよけません。',
 ]),

 ('h2', 'さらに先へ', 'plus'),
 ('p', '**{N:Exemples}** で「ダンジョンの見張り」を開き、ドアを閉めて道が変わるのを見てみましょう。[動き方](guide:comportement#patrouille) と [背景を塗る](guide:pinceau-2d) も読んでみてください。'),
]
