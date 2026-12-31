"""Guide « Parcours » (YopNext), langue tr. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Düşmanların yolunu çizmek'
MENU = 'Güzergâh oluşturmak'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "YopNext'te düşmanların, bir arabanın ya da bir nöbetçinin izlediği yolu parmağınla çiz: dönüşler, kavşaklar, molalar. Gerisini “Güzergâhı izle” düğümü yapar."
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ YopNext için, 309 sürümünden itibaren.'
PIED = 'YopNext · Güzergâh oluşturmak'
BLOCS = [
 ('h2', 'Ne işe yarar', 'but'),
 ('p', 'Kalene doğru ilerleyen canavarlar, devriye gezen bir nöbetçi, raylarda bir tren: sahneye parmağınla bir **güzergâh** çizersin, nesnelerin onu kendiliğinden izler. Oyun sırasında görünmez.'),
 ('h2', '1. Yolu çizmek', 'dessiner'),
 ('ol', ['2D bir sahnede **{N:+ Ajouter...}**, sonra **{N:Créer un parcours}** düğmesine dokun.', '3 noktalı bir yol hazır gelir. Sahneye dokun: yol parmağına kadar uzar.', 'Taşımak için bir noktayı, araya nokta eklemek için küçük bir **+** işaretini sürükle.']),
 ('img', 'parcours_1.jpg', 'Yol 3 noktayla gelir: yeşil başlangıç, kırmızı varış'),
 ('h2', '2. Kavşak yapmak', 'carrefour'),
 ('ol', ['Yolun bir noktasına dokun: yanında **mavi bir ok** belirir.', 'Bu oku boş bir yere çek: ikinci bir çıkış yapar. Başka bir noktaya çek: ona bağlanır.', 'Nokta bir eşkenar dörtgene dönüşür ve pencere çıkışın nasıl seçileceğini sorar.']),
 ('ul', ['**{N:Au hasard}**: her çıkışın şansını − ve + ile ayarla.', '**{N:Chacun son tour}**: ilki 1. çıkışa, sonraki 2. çıkışa gider ve böyle sürer.', '**{N:Selon une variable}**: değişken 1 ise 1. çıkış, 2 ise 2. çıkış. Tren makası için kullanışlıdır.']),
 ('img', 'parcours_2.jpg', 'İki çıkışlı bir kavşak: eşkenar dörtgen seçilen noktadır'),
 ('h2', '3. Yolu ayarlamak', 'regler'),
 ('ul', ['**{N:Attendre ici}**: nesne bu noktada birkaç saniye durur.', '**{N:Départ ici}**: yol bu noktadan başlar.', '**{N:Enlever le point}**: komşu noktalar birleşir.', '**{N:Virages arrondis}**: birden değil, yumuşakça döner.', '**{N:Voir passer}**: küçük yuvarlaklar oyunu başlatmadan yolu dolaşır.', '**{N:Fini}** güzergâhı kapatır. Geri dönmek için: ona dokun, sonra **{N:Réglages}** penceresinde **{N:Modifier le parcours...}**.']),
 ('img', 'parcours_3.jpg', 'Yumuşak dönüşlerle **{N:Voir passer}**'),
 ('h2', '4. İzletmek', 'suivre'),
 ('ol', ['Düğümlerde, istediğin olaydan sonra **{N:Suivre le parcours}** ekle.', 'Nesneyi, sonra güzergâhı seç: sahnedeki ilki zaten seçilidir.', 'Oyunu başlat: nesne başlangıca geçer ve yola çıkar.']),
 ('ul', ['Sonunda: **{N:Une fois}** durur, **{N:En boucle}** yeniden başlar, **{N:Aller-retour}** geri döner.', 'Birden çoksa: **{N:En file}**, yan yana **{N:Chacun sa voie}** ya da biri daha hızlıysa **{N:Ils se dépassent}**.', 'Resmi: sola giderken **{N:Image retournée}** ya da üstten görünen bir araba için **{N:Image qui tourne}**.']),
 ('img', 'parcours_4.jpg', 'Düğüm: nesne, güzergâh, sonunda ne yapacağı, hızı'),
 ('h2', '5. Vardığında', 'arrivee'),
 ('p', '**{N:Quand arrive au bout du chemin}** düğümü her varışta çalışır: örneğin bir can eksilt, sonra düşmanı yok et. Bir canavar dalgası için **{N:Faire apparaître}** ile kopyalar oluştur ve her kopyaya güzergâhı izlet.'),
 ('h2', '6. Başka bir sahnede kullanmak', 'autre-scene'),
 ('p', '**{N:Fini}** güzergâhı projenin dosyalarına da koyar: **{N:Assets...}**, **{N:Parcours}** klasörü. Orada adını değiştirebilir, çoğaltabilir ya da silebilirsin.'),
 ('ul', ['Öteki sahneyi aç, sonra **{N:Assets...}**, **{N:Parcours}** klasörü: güzergâhı seç ve **{N:Placer}** düğmesine dokun.', 'Bu bir **kopyadır**: onu değiştirmek ilk sahnedeki güzergâhı değiştirmez.', '**{N:Modifier}**, bu güzergâh açık sahnedeyse çizimi yeniden açar.']),
 ('img', 'parcours_5.jpg', 'Her yolun küçük bir çizimiyle güzergâh klasörü'),
 ('h2', 'Bilmekte fayda var', 'savoir'),
 ('ul', ['Başlangıcına dönen bir yol sonsuza dek döner: varışı yoktur.', '**{N:Course (en boucle)}**, kavşaksız, halka biçimli bir yolda çalışır.', 'Güzergâh listedeki bir nesnedir: taşıyabilir, büyütebilir ya da çoğaltabilirsin.', "Yalnızca 2D sahnelerde. 3D'de **{N:Étapes par tag}** kullan: aynı etiketi taşıyan nesneler durak olur."]),
 ('h2', 'Daha fazlası', 'plus'),
 ('p', 'Karakterlerini durdurmak için: [çok noktalı bölge](guide:zone-points). Diğer hareket biçimleri: [davranış](guide:comportement).'),
]
