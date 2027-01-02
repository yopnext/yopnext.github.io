"""Guide « Peindre un décor (2D) » (YopNext), langue : tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "YopNext'te 2D dekor boyama: fırça, dikdörtgen ve silgi"
MENU = "Dekor boyama (2D)"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te 2D oyununun dekorunu parmağınla boya: fırça, dikdörtgen ve silgi, kare kare. Her resim basit bir arka plan, katı bir zemin veya toplanacak bir nesne olabilir."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 328 sürümünden itibaren."
PIED = "YopNext · Dekor boyama (2D)"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Resimleri tek tek yerleştirmek yerine parmağınla boyarsın: tek bir hareketle bir zemin, bir duvar veya bir sıra altın. Kahramanın neyin içinden geçip neyin içinden geçemeyeceğini de sen seçersin."),

 ('h2', "Fırçayı açmak", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "Alttaki şerit: önce araçlar, sonra resimlerin"),
 ('ol', [
  "2D bir sahnede **{N:+ Ajouter...}** düğmesine, sonra **{N:Outils}**, **{N:Pinceau de décor}** ve **{N:Ajouter}** düğmelerine dokun.",
  "Izgara açılır ve ekranın altında bir şerit belirir.",
  "Bir resme dokun. Yeni bir resim eklemek için şeridin ilk karesine dokun.",
 ]),
 ('tip', "Başka bir yol: ızgara penceresinde **{N:Peindre avec cette grille...}** düğmesi vardır. Karelerin boyutunu seçmek için şunu oku: [Mıknatıslı ızgara (2D)](guide:grille-2d)."),

 ('h2', "Boyamak, doldurmak, silmek", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "Taş duvar hareket sırasında, kare sayısıyla birlikte çizilir"),
 ('ul', [
  "**{N:Pinceau}**: bir kareye dokun veya birkaç kareyi doldurmak için parmağını kaydır.",
  "**{N:Rectangle}**: bir köşeden diğerine kaydır, içi tamamen dolar.",
  "**{N:Gomme}**: boyanmış olanı kaldırmak için üzerinde kaydır. Başka yolla yerleştirdiklerine bir şey olmaz.",
  "**−** ve **+**: ağaç gibi büyük bir resim birkaç kare kaplayabilir.",
 ]),
 ('tip', "Görünümü taşımak için iki parmakla kaydır, son hareketi geri almak için ↶ düğmesine dokun."),

 ('h2', "Arka plan mı, katı mı, nesne mi?", 'choix'),
 ('p', "Boyamadan önce resmin ne yapacağını seç:"),
 ('ul', [
  "**{N:Décor}**: kahraman önünden geçer, hiçbir şey onu durdurmaz. Ağaç, çalı, çiçek için.",
  "**{N:Solide}**: kahraman üzerinde yürür ve ona çarpar. Zemin veya duvar için.",
  "**{N:Objet}**: her kare gerçek bir nesne olur; toplanacak bir altın veya bir düşman için. İlkini iyi ayarla (etiketi, davranışı): sonrakiler onun kopyasıdır.",
 ]),
 ('att', "**Dikkat: {N:Objet} olarak boyadığın şey katmana GİRMEZ.** Hepsi [Katmanlar](guide:pinceau-2d#calques) bölümünde anlatılıyor."),
 ('p', "Şerit açıkken katı olanların çevresi turuncu, nesnelerin çevresi mordur. Bu renkler oyunda asla görünmez. Her resim kendi seçimini korur."),
 ('tip', "**Bu seçim, bundan sonra boyayacağın resimler için geçerlidir.** Tuğlayı **{N:Décor}** yerine **{N:Solide}** yaparsan, önceden boyanmış tuğlalar değişmez: yeni boyayacakların katı olur. Eskiler için şunu oku: [Boyanmış olanı değiştirmek](guide:pinceau-2d#changer)."),

 ('h2', "Boyanmış olanı değiştirmek", 'changer'),
 ('img', 'pinceau2d_3.jpg', "İlk tuğla arka plan oldu, diğer ikisi katı kaldı"),
 ('ol', [
  "Şeritte resme, sonra **{N:Décor}**, **{N:Solide}** veya **{N:Objet}** düğmesine dokun. Sahnede henüz hiçbir şey değişmez.",
  "Parmağını değiştirmek istediğin parçaların üzerinden geçir: yalnızca onlar değişir.",
  "Ya da **{N:Tout changer (%1)}** düğmesine dokun: bu resmin bütün parçaları değişir. Sayı kaç tane olduğunu söyler.",
 ]),
 ('tip', "Turuncu çizgiye bak: kaybolursa kahraman artık o parçanın içinden geçebilir."),

 ('h2', "Resim sayfasıyla boyamak", 'planche'),
 ('p', "Sayfa, içinde bir sürü küçük çizim olan büyük bir resimdir: zeminler, ağaçlar, evler. YopNext onu kendisi keser."),
 ('img', 'pinceau2d_4.jpg', "Ağaç sayfadan bütün olarak alındı, sonra tuğlaların üstüne boyandı"),
 ('ol', [
  "Şeritteki **{N:Planche}** karesine dokun, sonra resmini seç. Bir resim içe de aktarabilirsin.",
  "Sayfa sahnenin yanında açılır; ekranı dik tutuyorsan şeridin üstünde açılır. Bir çizime dokun: birkaç kare kaplasa bile bütün olarak alınır.",
  "Hemen sahnede boya. Sayfa, çarpısına dokunana kadar açık kalır.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Üç karelik bir alan tek hareketle alındı, sonra tek dokunuşla boyandı"),
 ('ul', [
  "**Parmağını sayfanın üzerinde sürükle**: bütün alan tek bir büyük resim olarak alınır.",
  "**{N:Carreau}**: kesim uymuyorsa boyutu − ve + ile değiştir. **{N:Écart}**, çizimler arasında boşluk olduğunda işe yarar.",
  "**{N:Garder dans le bandeau}**: seçili çizim şeritte saklanır, sayfa kapalıyken de bulursun. **{N:Enlever du bandeau}** onu çıkarır.",
 ]),
 ('tip', "Toprak gibi dolu bir kare başlangıçta **{N:Solide}** olur; ağaç veya çiçek **{N:Décor}** olur. Boyamadan önce başka bir şey seçebilirsin."),

 ('h2', "Katmanlar: önde veya arkada", 'calques'),
 ('p', "Katman saydam bir kâğıt gibidir: birine arka planı, diğerine zemini boyarsın. Fırça, dikdörtgen ve silgi yalnızca seçili katmanda çalışır, diğerlerini bozmaz."),
 ('att', "**{N:Objet} OLARAK BOYADIĞIN ŞEY KATMANA GİRMEZ.** Top veya papatya gibi bazı resimler kendiliğinden **{N:Objet}** olarak başlar. Katmana boyamak için önce **{N:Décor}** veya **{N:Solide}** düğmesine dokun."),
 ('img', 'pinceau2d_7.jpg', "Nesne olarak boyanan papatya ayrı durur: “Sol” (zemin) katmanında değildir, mesaj da bunu söyler"),
 ('img', 'pinceau2d_6.jpg', "Katmanlar penceresi: listenin üstündeki önde durur, kahramanın adı da onun yerini gösterir"),
 ('ol', [
  "Şeritte turuncu **{N:Calque : %1}** düğmesine dokun: liste açılır.",
  "Bir katmana boyamak için adına dokun. Adı şeritte görünür.",
  "Yeni bir katman için turuncu düğmenin yanındaki **+** düğmesine veya listenin altındaki **+ {N:Calque}** düğmesine dokun.",
 ]),
 ('ul', [
  "**Göz**: boyarken katmanı gizler. Oyunda yine de görünür.",
  "**Kilit**: katmanı korur, fırça ve silgi artık ona dokunmaz.",
  "**▲ ve ▼**: katmanı öne veya arkaya alır, kahramana göre de.",
  "**Kalem**: adını değiştirir.",
  "**Çöp kutusu**: katmanı ve üzerine boyanan her şeyi siler. ↶ geri getirir.",
 ]),
 ('tip', "**{N:Calques}** penceresi başlığından taşınır, kenarlarından büyütülür. **−** onu küçültür, bir dahaki sefere yine aynı yerde olur."),
 ('tip', "Aynı katmandaki bir resmin üzerine boyamak onun yerine geçer. Duvarı silmeden önüne çiçek koymak için çiçeği başka bir katmana boya."),
 ('tip', "Bütün bir katmanı taşımak için şeridi kapat, sahnedeki nesneler listesinde adına dokun, sonra sürükle."),

 ('h2', "Şeridi kenara almak", 'bandeau'),
 ('ul', [
  "**Soldaki dört ok**: şeridi taşımak için sürükle. Tek dokunuş onu ekranın üstüne veya altına gönderir.",
  "**Sağdaki çapraz ok**: şeridi büyütmek ve daha çok resim görmek için çek. Tek dokunuş da olur.",
  "**Üçgen**: sahneyi daha iyi görmen için şerit katlanır.",
  "**Çarpı**: şerit kapanır. Daha sonra devam etmek için sahnede **{N:Décor peint}** nesnene, sonra ayarlarında **{N:Peindre...}** düğmesine dokun.",
 ]),

 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Çizimim katmanda değil**: **{N:Objet}** olarak boyanmış. **{N:Décor}** veya **{N:Solide}** seç, sonra yeniden boya.",
  "**Hiçbir şey boyanmıyor**: seçili katman gizli veya korumalı. Listeyi aç, sonra gözüne veya kilidine dokun.",
  "**Kahraman zeminden düşüyor**: zeminin turuncu çizgisi yok. Resmini seç, **{N:Solide}** düğmesine, sonra **{N:Tout changer (%1)}** düğmesine dokun.",
  "**Kahraman bir ağaca çarpıyor**: bu tam tersi, o ağaç için **{N:Décor}** seç.",
  "**Parmağım boyamak yerine görünümü taşıyor**: hiçbir araç açık değil. **{N:Pinceau}** düğmesine dokun.",
  "**Bir altını toplayamıyorum**: arka plan olarak boyanmış. **{N:Objet}** seç, sonra **{N:Quand se touchent}** düğümünü kullan.",
 ]),
 ('p', "3D'de ızgaranın kendi fırçası vardır, şunu oku: [Izgarayla inşa etmek (3D)](guide:grille)."),
]
