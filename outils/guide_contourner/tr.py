TITRE = "YopNext'te duvarların etrafından dolaşan düşmanlar"
MENU = 'Duvarları dolaşan düşmanlar (2D)'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "YopNext'te bir düşman kahramana giden yolu kendi bulur: duvarların etrafından dolaşır ve açık kapılardan geçer. Tek bir düğümle ya da devriye ile hiç düğüm olmadan."
DEPUIS = 'ℹ️ YopNext için, 320 numaralı sürümden itibaren. Ekran görüntüleri Fransızcadır.'
PIED = 'YopNext · Duvarları dolaşan düşmanlar (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Yukarıdan görülen bir zindanda ya da labirentte düşman yolunu kendi arar. Kare ya da nokta yerleştirmen gerekmez: duvarlarına bakar.'),
 ('img', 'contourner_1.jpg', 'Kırmızı olan, mavi kahramana ulaşmak için duvarların etrafından dolaştı. Gri olan düz gider: duvara takılır'),

 ('h2', 'Bir düğümle', 'noeud'),
 ('ol', [
  'Kahramanını koy ve **{N:Personnage vu de dessus}** olarak ayarla. Duvarlarını **{N:Solide (ne bouge pas)}** yap.',
  'Düşmanı koy ve onu da **{N:Personnage vu de dessus}** yap, **{N:Commandes}** ayarı **{N:Aucune}** olsun.',
  'Düğümlerde **{N:Au démarrage}** düğümünü **{N:Poursuivre}** düğümüne bağla: önce düşman, sonra kahraman.',
  '**{N:▶  Jouer}** düğmesine dokun ve bir duvarın arkasına saklan: etrafından dolaşır.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'İki düğüm yeter'),
 ('ul', [
  '**{N:Contourne les murs}** ya da **{N:Va tout droit}**: yeni bir düğüm dolaşır. Eski projelerinde hiçbir şey değişmez: diğerini seçene kadar düz gider.',
  "**{N:Sans passage : s'approche}**: her yer kapalıysa kahramana olabildiğince yaklaşır.",
  '**{N:Sans passage : attend}**: her yer kapalıysa durur. Bir geçit açılır açılmaz yeniden yürür.',
 ]),

 ('h2', 'Düğüm olmadan devriye gezen bir bekçi', 'patrouille'),
 ('ol', [
  'Bekçiyi **{N:Patrouille}** yap, sonra **{N:Réglages...}** düğmesine dokun.',
  '**{N:Départ vers}** ayarını **{N:Haut}** ya da **{N:Bas}** yap: böylece her yöne gidebilir.',
  '**{N:Poursuit le héros (m)}** kutusuna bir mesafe yaz, örneğin `5`.',
  "İki ayar belirir: **{N:Devant un mur}** (**{N:Contourne}** seç) ve **{N:Sans passage}** ({N:S'approche} ya da {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'Devriye ve iki ayarı: {N:Devant un mur} ve {N:Sans passage}'),
 ('p', 'Kahraman çok uzaktaysa bekçi duvarların etrafından dolaşarak yerine döner ve devriyesine devam eder.'),

 ('h2', 'Neler duvar sayılır', 'murs'),
 ('ul', [
  '**{N:Solide (ne bouge pas)}** olan nesneler, fırçayla boyanmış katı dekor ve engelleyen [çok noktalı bölgeler](guide:zone-points).',
  'Duvar değildir: **{N:Décor (traversable)}** ve **{N:Capteur (détecte, sans choc)}** işaretli bir nesne.',
  '**{N:Tombe (gravité)}** olan bir sandık da duvar değildir: düşman onu iter.',
  'Düşman kendi boyutunu hesaba katar: büyük bir canavar küçük bir aralıktan geçemez.',
 ]),
 ('tip', 'Oyun sırasında açılan ya da kapanan bir kapı yolunu değiştirir: yenisini kendi arar.'),

 ('h2', 'Çalışmazsa', 'souci'),
 ('ul', [
  '**Duvara takılıp kalıyor**: düğümün **{N:Contourne les murs}** üzerinde olduğuna bak.',
  '**Hareket etmiyor**: geçit onun için çok dar olabilir. Düşmanı küçült ya da koridoru genişlet.',
  '**Duvarların içinden geçiyor**: duvarların **{N:Décor (traversable)}** olarak ayarlı. Onları **{N:Solide (ne bouge pas)}** yap.',
  '**{N:Devant un mur} ayarını göremiyorum**: **{N:Départ vers}** ayarı **{N:Haut}** ya da **{N:Bas}** olmalı, **{N:Poursuit le héros (m)}** kutusunda da bir mesafe olmalı.',
  '**Oyunum yandan görünüyor ya da 3D**: orada düşman hep düz gider.',
  '**Düşmanlarım üst üste biniyor**: duvarların etrafından dolaşırlar ama birbirlerinden kaçınmazlar.',
 ]),

 ('h2', 'Daha ileri gitmek için', 'plus'),
 ('p', '**{N:Exemples}** bölümünde “Zindanın bekçileri” projesini aç ve yol değiştirdiklerini görmek için kapıyı kapat. Şunları da oku: [Davranış](guide:comportement#patrouille) ve [Dekor boyama](guide:pinceau-2d).'),
]
