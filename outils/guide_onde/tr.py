TITRE = "YopNext'te bir şok dalgası"
MENU = 'Şok dalgası'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "YopNext'te tek bir düğüm, 2D'de ve 3D'de görüntüyü büken bir şok dalgası çıkarır: patlama, gemi motoru, çok güçlü bir darbe. Bir gemi ve kara dumanı örneğiyle."
DEPUIS = 'ℹ️ YopNext için, 321 numaralı sürümden itibaren.'
PIED = 'YopNext · Şok dalgası'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', "Bir nesneden bir halka çıkar, büyür ve arkasındaki görüntüyü büker; sanki hava kıvrılıyormuş gibi. Patlama, gemi motoru ya da çok güçlü bir darbe için harikadır. Tek bir düğüm yeter; 2D'de de 3D'de de aynısı."),
 ('img', 'onde_1.jpg', 'Dalga, geminin çevresindeki gökyüzünü büküyor'),

 ('h2', 'Bir dalga çıkarmak', 'noeud'),
 ('ol', [
  'Düğümlere bir olay ekle, örneğin **{N:Au clic sur un objet}**.',
  'Onu **{N:Onde de choc}** düğümüne bağla (**{N:Particules et effets}** bölümünde) ve dalganın çıkacağı nesneyi seç.',
  '**{N:▶  Jouer}** düğmesine, sonra nesneye dokun: dalga çıkar.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Gemiye dokunmak güçlü bir dalga çıkarır'),
 ('tip', 'Sahneye bir şey koyman gerekmez: dalga nesnenin ortasından çıkar. Nesne yoluna devam etse bile dalga doğduğu yerde kalır.'),

 ('h2', 'Ayarlar', 'reglages'),
 ('ul', [
  '**Güç**: {N:Légère}, {N:Normale}, {N:Forte} ya da {N:Énorme}.',
  '**{N:Taille (m)}**: halkanın nesnenin çevresinde ne kadar yayılacağı.',
  '**{N:Secondes}**: ne kadar süreceği. Kısa olursa sert bir darbe, uzun olursa yavaş bir dalga olur.',
  '**{N:Bords simples}** ya da **{N:Bords colorés}**: renklerle kenar biraz gökkuşağı gibi parlar.',
 ]),

 ('h2', 'Bir gemi ve kara dumanı', 'vaisseau'),
 ('p', 'Duman bu düğümde değildir: [Parçacıklar](guide:particules) aracının gemiye bağlı bir efektidir.'),
 ('ol', [
  '**{N:Outils}**, sonra **{N:Particules...}** düğmesine dokun ve **{N:Fumée}** modelini seç.',
  '**{N:Apparence}** sayfasında neredeyse siyah renkler seç ve **{N:Opacité}** değerini yükselt.',
  "**{N:Mouvement}** sayfasında **{N:Direction}** ayarını geminin arkasına çevir. 3D'de bunun yerine **{N:Avant / arrière}** ayarını sonuna kadar arkaya çek.",
  '**{N:Enregistrer}**, sonra **{N:Poser dans la scène}** düğmesine dokun ve dumanı geminin arkasına yerleştir.',
  'Dumana dokun ve ayarlarında **{N:Parent}** için gemiyi seç: duman onu her yerde izler ([daha fazlası](guide:parents)).',
  'Düzenli dalgalar için **{N:Toutes les}** düğümünü gemiyle **{N:Onde de choc}** düğümüne bağla.',
 ]),
 ('img', 'onde_2.jpg', "Aynı efekt 3D'de: dalga geçerken sütunlar bükülüyor"),

 ('h2', 'Çalışmazsa', 'souci'),
 ('ul', [
  '**Neredeyse hiçbir şey görünmüyor**: dalga arkasında olanı büker. Düz renkli bir arka planda bükülecek bir şey yoktur. Dekor ekle: yıldızlar, ağaçlar, duvarlar.',
  "**3D'de dalga yok**: **{N:Qualité 3D}** ayarı **{N:Basse}** iken ya da cihaz zorlandığı için **{N:Automatique}** kaliteyi düşürdüğünde dalga kapanır. Bu ayar [sahne ayarlarında](guide:scene).",
  "**Düğmelerim de bükülüyor**: 2D'de dalga, düğmeler dahil bütün görüntüyü büker. 3D'de HUD düğmeleri kıpırdamaz.",
  '**Bir dalga birden kayboluyor**: aynı anda en fazla 6 dalga olur. En eskisi yerini bırakır.',
 ]),

 ('h2', 'Daha ileri gitmek için', 'plus'),
 ('p', "**{N:Exemples}** bölümünde “Karanlık gemi” örneğini aç: dalgayı ve dumanı önce 2D'de, sonra 3D'de gösterir."),
]
