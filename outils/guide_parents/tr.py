"""Guide « Parents, enfants et groupes » (YopNext), langue tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Ebeveynler, çocuklar ve gruplar"
MENU = "Ebeveynler ve gruplar"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te bir nesnenin ebeveyni olabilir: kılıç kahramanı izler, can çubuğu düşmanı izler. Gruplar nesne listesini düzenler; tek dokunuşla gizlenir ya da kilitlenir."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 294 numaralı sürümden itibaren."
PIED = "YopNext · Ebeveynler ve gruplar"
BLOCS = [

 ('h2', "Ne işe yarar", 'but'),
 ('p', "Bir **çocuk**, **ebeveynini** izler: ebeveyn hareket edince, dönünce, büyüyünce ya da ters dönünce çocuk da aynısını yapar. Kahramanın elindeki kılıç, bir şapka, düşmanın üstündeki can çubuğu ya da bir uzay gemisinin alevleri için çok uygundur."),
 ('p', "Bir **grup** ise hiçbir şeyi hareket ettirmez: nesne listesini düzenler, tıpkı bir klasör gibi."),

 ('h2', "1. Bir nesneye ebeveyn vermek", 'parent'),
 ('p', "İki yol var, hoşuna gideni seç."),
 ('ul', [
  "**Menüyle**: nesneye dokun, **{N:Réglages}** penceresini aç, sonra **{N:Place}** bölümüne geç. En altta, **{N:Parent}** menüsü sahnedeki nesneleri gösterir: ebeveyn olacak nesneye dokun.",
  "**Sürükleyerek**: **{N:Objets de la scène}** listesinde parmağını bir satırın üstünde biraz tut, sonra satırı ebeveyni olacak nesnenin üstüne sürükle. Küçük bir etiket ne olacağını söyler.",
 ]),
 ('img', 'parents_1.jpg', "\"Sol 2\", \"Plateforme\" üstüne sürükleniyor: etiket bunu söylüyor. Sağda {N:Parent} menüsü"),
 ('tip', "Hata mı yaptın? **↶** simgesine dokun: her şey eskisi gibi olur."),

 ('h2', "2. Nesne listesini okumak", 'liste'),
 ('ul', [
  "Çocuk, ebeveyninin altına, biraz sağa kaydırılmış olarak ve küçük bir köşe işaretiyle **└** yazılır.",
  "Ebeveynin önündeki **▼** oku, yer kazanmak için çocuklarını katlar. Onları yeniden görmek için oka bir daha dokun.",
  "Bir çocuğun da kendi çocukları olabilir.",
 ]),

 ('h2', "3. Ebeveyni kaldırmak", 'enlever'),
 ('p', "**{N:Parent}** menüsünde **{N:(aucun)}** seç. Ya da çocuğun satırını listenin boş bir yerine sürükle: etikette **{N:libre}** yazar."),
 ('img', 'parents_2.jpg', "Açılmış {N:Parent} menüsü: {N:(aucun)} ebeveyni kaldırır"),

 ('h2', "4. Çocuk neleri izler", 'suit'),
 ('ul', [
  "**Konum**: ebeveyniyle birlikte yer değiştirir.",
  "**Dönüş**: ebeveyninin çevresinde döner.",
  "**Boyut**: onunla birlikte büyür ve küçülür.",
  "**Ayna** (2D'de): kahraman sola gitmek için döndüğünde kılıcı öbür tarafa geçer.",
 ]),
 ('p', "Bu, hem düzenleyicide hem de oyun sırasında çalışır. Çocuk özgür kalır: düğümlerin onu yine hareket ettirebilir, yalnızca ebeveyni de onu yanında taşır."),
 ('tip', "Bir ebeveynde **{N:Dupliquer}** çocuklarını da kopyalar. Bir ebeveyni silersen çocukları silinmez: bir basamak yukarı çıkarlar."),

 ('h2', "5. Gruplarla düzenlemek", 'groupes'),
 ('ul', [
  "Bir nesneye, sonra **{N:Nouveau groupe}** düğmesine dokun: nesne yeni bir gruba girer.",
  "Başka bir nesne eklemek için satırını grubun başlığına sürükle ya da **{N:Réglages}** penceresindeki **{N:Groupe}** menüsünden grubu seç.",
  "Adını değiştirmek için grubun başlığına, grubu kaldırmak için **{N:Défaire}** düğmesine dokun (nesneler kalır).",
  "Başlıktaki göz ve kilit, gruptaki bütün nesneleri bir kerede gizler ya da kilitler.",
  "**▼** oku grubu katlar.",
 ]),

 ('h2', "Bilmekte fayda var", 'savoir'),
 ('ul', [
  "Bir nesne kendi ebeveyninin ebeveyni olamaz: YopNext bunu önermez.",
  "Çocuğun **{N:Groupe}** menüsü yoktur: ebeveyniyle birlikte saklanır.",
  "Ebeveyni izleyen ayna 2D'de, tek resimle ya da bir dizi resimle çalışır.",
  "Çocuk ayrıca fizikle de hareket ediyorsa (düşüyor, yuvarlanıyor) onu ikisi birden çeker: çocuk için **{N:Décor (traversable)}** seçmek daha iyidir.",
 ]),

 ('h2', "Daha fazlası", 'plus'),
 ('p', "Pencerenin bütün ayarları [Bir nesnenin ayarları](guide:objet) rehberinde. Yeniden kullanılan, birkaç parçadan oluşan bir nesne için [Prefab oluşturmak](guide:prefab) rehberine bak."),
]
