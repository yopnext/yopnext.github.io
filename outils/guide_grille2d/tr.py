"""Guide « La grille aimantée (2D) » (YopNext), langue : tr. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "YopNext'te 2D mıknatıslı ızgara"
MENU = "Mıknatıslı ızgara (2D)"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te 2D sahnenizde bir ızgara gösterin: platformlar, tuzaklar ve dekorlar karelere kenar kenara, boşluksuz yapışır. Boyut, renk ve başlangıç ayarlanabilir."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 310 sürümünden itibaren."
PIED = "YopNext · Mıknatıslı ızgara (2D)"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "2D bir sahnede mıknatıslı ızgara, nesneleri düzgün ve kenar kenara koymaya yardım eder: platformlar, zeminler, tuzaklar, kutular. Oyun sırasında hiç görünmez."),

 ('h2', "Izgarayı açmak", 'allumer'),
 ('img', 'grille2d_1.jpg', "Izgara açık, penceresiyle: ızgara düğmesi mavi"),
 ('ol', [
  "2D bir sahne açın ve yukarıda, **{N:Déplacer}** düğmesinin yanındaki ızgara düğmesine dokunun. Mavi olur ve pencere açılır.",
  "Seçmek için bir nesneye dokunun. Pencere kaç kare kapladığını söyler.",
  "Nesneyi sürükleyin: en yakın kareye yapışır.",
 ]),
 ('tip', "Izgarayı açmak hiçbir şeyi oynatmaz. Çarpı pencereyi kapatır ama ızgara açık kalır: pencereyi yeniden görmek için ızgara düğmesine, kapatmak için bir kez daha dokunun."),

 ('h2', "Koymak, çoğaltmak, büyütmek", 'poser'),
 ('ul', [
  "**Sürüklemek**: nesnenin konacağı yer mavi görünür. Altı her zaman bir çizgiye oturur: küçük bir kutu gerçekten zemine değer.",
  "**{N:Dupliquer}**: kopya hemen yanına, ilk boş yere konur.",
  "**Bir tutamacı çekmek**: kenar bir çizgide durur, karşısındaki kıpırdamaz.",
  "**Nesne eklemek**: nesne doğrudan bir karenin içine gelir.",
 ]),
 ('img', 'grille2d_2.jpg', "Hareket sırasında kare mavidir"),
 ('img', 'grille2d_3.jpg', "İki kez çoğaltılmış bir platform: hiç boşluk yok"),

 ('h2', "Kare boyutunu seçmek", 'taille'),
 ('ul', [
  "**−** ve **+** ya da **{N:Cases (px)}** kutusuna bir sayı yazın. 100 piksel 1 metredir: oyun ekranı o zaman 16 × 9 karedir.",
  "**{N:Comme l'objet}**: kareler seçili nesnenin boyutunu alır.",
  "**{N:Coller l'objet}**: seçili nesneyi en yakın kareye koyar. Başlanmış bir bölüm için kullanışlıdır.",
  "**{N:Voir}** ve **{N:Aimanter}** ayrıdır: nesneler yapışmadan ızgarayı görebilirsiniz.",
 ]),
 ('tip', "Bütün bir bölümü parmağınla doldurmak için şunu oku: [Dekor boyama (2D)](guide:pinceau-2d)."),

 ('h2', "Diğer ayarlar", 'reglages'),
 ('img', 'grille2d_4.jpg', "Hepsini görmek için {N:Plus...} düğmesine dokunun"),
 ('ul', [
  "**{N:Cases carrées}**: genişliği ve yüksekliği ayrı seçmek için kapatın.",
  "**{N:Couleur}**, **{N:Visibilité}** ve **{N:Épaisseur}**: ızgarayı dekorunuzun üzerinde iyi görmek için.",
  "**{N:Devant les objets}** ya da **{N:Derrière les objets}**: ızgaranın çizildiği yer.",
  "**{N:Au centre}**: sahnenin ortasında bir kare, **{N:Placer sur la case}** düğümünün kareleri gibi. **{N:À l'objet}**: ızgara seçili nesneden başlar.",
  "**{N:Le dessin}**: resmin çevresindeki boşluk sayılmaz. **{N:Toute l'image}**: sayılır.",
 ]),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Nesne karesinden taşıyor**: boyutu tam kare sayısı değil. Bir tutamacı çekin ya da **{N:Comme l'objet}** düğmesine dokunun.",
  "**İki resim arasında boşluk kalıyor**: **{N:Plus...}** içinde **{N:Le dessin}** seçin.",
  "**Büyütünce yalnızca bir kenar oturuyor**: nesne oranlarını koruyor. **{N:Largeur, hauteur}** yanındaki zinciri kapatın.",
  "**Tutamaçlar yapışmıyor**: nesne eğik döndürülmüş.",
 ]),
 ('p', "3D'de ızgaranın katları, fırçası ve dikdörtgeni de vardır: okuyun: [Izgarayla inşa etmek (3D)](guide:grille)."),
]
