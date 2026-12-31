"""Guide « Zone à plusieurs points » (YopNext), langue tr. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Çok noktalı bölge çizmek'
MENU = 'Çok noktalı bölge'
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te görünmez bir duvarı, bir gölün kıyısını ya da seviyenin sınırını parmağınla çiz: girmek yasak, çıkmak yasak ya da yalnızca algılama. Bir düğme de sahnede engelleyen her şeyi gösterir."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 307 sürümünden itibaren."
PIED = 'YopNext · Çok noktalı bölge'
BLOCS = [
 ('h2', 'Ne işe yarar', 'but'),
 ('p', 'Görünmez bir duvar, bir gölün kıyısı, bir uçurum, bütün seviyenin sınırı: **çok noktalı bölge** parmakla, doğrudan sahnede, istediğin biçimde çizilir. Oyun sırasında görünmez.'),
 ('h2', '1. Bölgeyi çizmek', 'dessiner'),
 ('ol', ['Bir 2D sahnede **{N:+ Ajouter...}** düğmesine, sonra **{N:Zone à plusieurs points}** seçeneğine dokun.', 'Ekranın ortasında 4 noktalı bir dikdörtgen belirir: noktalarını sürükleyerek ona kendi biçimini ver.', 'Sıfırdan başlamak mı istiyorsun? **{N:Tout effacer}** düğmesine, sonra sahneye dokun: her dokunuş bir nokta koyar, ilk noktaya dokunmak konturu kapatır.']),
 ('img', 'zone_points_0.jpg', 'Bölge dikdörtgen olarak gelir: geriye noktalarını taşımak kalır'),
 ('tip', 'İki parmakla nokta koymadan görünümü kaydırırsın.'),
 ('h2', '2. Ne yapacağını seçmek', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (kırmızı): içine kimse giremez. Bir duvar, bir kaya, bir göl için.", '**{N:Interdit de sortir}** (mavi): içindeki artık dışarı çıkamaz. Bir seviyenin ya da arenanın sınırı için.', '**{N:Ne bloque pas}** (yeşil): içinden geçilir ama dokunulduğunu bilir.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: gölge gidilemeyen taraftadır'),
 ('h2', '3. Biçimi değiştirmek', 'changer'),
 ('ul', ['Bir noktayı taşımak için sürükle.', 'Oraya nokta eklemek için küçük bir **+** işaretini sürükle.', 'Bir noktaya dokun (beyaz olur), sonra **{N:Enlever le point}**.', 'Hata mı oldu? Ekranın üstündeki **↶** ve **↷** okları.', '**{N:Fini}** bölgeyi yerine koyar. Geri dönmek için: ona dokun, sonra **{N:Réglages}** penceresinde **{N:Modifier les points...}**.']),
 ('img', 'zone_points_2.jpg', 'Küçük + işaretleri nokta ekler; beyaz nokta az önce dokunulandır'),
 ('att', 'Kontur kendini keserse YopNext turuncu renkle uyarır: kesiştiği sürece bölge hiçbir şeyi engellemez.'),
 ('h2', '4. Dokunulunca tepki vermek', 'noeuds'),
 ('p', '**{N:Quand se touchent}** düğümü üç türle de çalışır: kahramanını ve bölgeyi seç. **{N:Interdit de sortir}** ile kahraman kenara gelince tetiklenir.'),
 ('h2', '5. Neyin engellediğini görmek', 'voir'),
 ('p', 'Kahramanın sebepsiz mi duruyor? Üst çubukta küçük tuğla duvarlı düğmeye dokun: karakterleri durduran her şey kırmızıyla çevrilir, görünmez ya da saydam olanlar bile. Kapatmak için yeniden dokun.'),
 ('img', 'zone_points_4.jpg', 'Kırmızı: sahnedeki katı olan her şey'),
 ('h2', 'Bilmekte fayda var', 'savoir'),
 ('ul', ['Bölge listedeki bir nesnedir: taşıyabilir, büyütebilir, döndürebilir, çoğaltabilirsin.', 'Parmakla seçmek için çizimine dokun: içine, **{N:Interdit de sortir}** için ise kenarına.', 'Yalnızca 2D sahnelerde.']),
 ('h2', 'Daha fazlası', 'plus'),
 ('p', 'Tek bir resmin biçimi için onun [temas alanını](guide:zone) ayarla. Hareket biçimleri: [davranış](guide:comportement).'),
]
