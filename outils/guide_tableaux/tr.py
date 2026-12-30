"""Guide « tableaux » (YopNext), langue : tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "YopNext'te veri tabloları"
MENU = "Veri tabloları"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "Canavarları, silahları ya da bir dükkânın fiyatlarını tabloda topla, sonra YopNext düğümleriyle oyunda kullan."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 304 sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Veri tabloları"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Tablo bilgileri düzenli tutar: her canavara bir satır, her özelliğe bir sütun (can, saldırı...). Bir sayıyı tek yerde değiştirirsin, bütün oyun ona uyar. Düşmanlar, silahlar, dükkân ya da bilgi yarışması için çok kullanışlı."),
 ('img', 'tableaux_1.jpg', "YopNext'in “Canavarlar” örneği: 5 canavar, 7 sütun"),
 ('h2', "Tablo oluşturmak", 'creer'),
 ('ol', [
  "**{N:Outils}** → **{N:Tableaux de données...}**, sonra **{N:+ Nouveau tableau}** düğmesine dokun. Alıştırma için **{N:Créer l'exemple « Monstres »}** düğmesine dokun.",
  "Sütun eklemek için sağ üstteki **+** işaretine dokun. Ona bir ad ve tür ver: **{N:Texte}**, **{N:Nombre}** veya **{N:Oui / Non}**.",
  "Her canavar ya da eşya için alttaki **{N:+ Ajouter une ligne}** düğmesine dokun.",
  "Yazmak için bir kutuya dokun, her şey dolunca **{N:Terminé}** düğmesine dokun.",
 ]),
 ('img', 'tableaux_2.jpg', "Bir sütunun adına dokununca: adı ve türü değişir ya da sütun silinir"),
 ('tip', "Kopyalamak, yukarı ya da aşağı taşımak veya silmek için bir satırın adına dokun."),
 ('h2', "Bir canavara değerlerini vermek", 'remplir'),
 ('p', "En kolayı: bir düğüm nesnenin bütün değişkenlerini tek seferde doldurur."),
 ('ol', [
  "Canavarını seç ve ona **sütunlarla aynı adı taşıyan** nesne değişkenleri ver: “life”, “attack”. Hepsi [Değişkenler](guide:variables) sayfasında anlatılıyor.",
  "**{N:Remplir depuis le tableau}** düğümünü koy: canavarı ve tabloyu seç, satırın adını yaz.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "Canavar, Orc'un canını ve saldırısını alır: 30 ve 6"),
 ('tip', "Büyük harfler ve aksanlar önemli değil: “Life” sütunu “life” değişkenini doldurur."),
 ('h2', "Rastgele bir canavar", 'hasard'),
 ('p', "Satır, ad yerine numara da kabul eder: 1 ilk satırdır. **{N:Ligne}** yanındaki yeşil baklavaya dokun ve **{N:Nombre au hasard}** düğümünü bağla."),
 ('img', 'tableaux/{langue}/hasard.png', "Tabloda 3 satır varsa: 1 ile 3 arası bir sayı"),
 ('h2', "Tek bir kutuyu okumak", 'lire'),
 ('p', "Yeşil **{N:Case du tableau}** düğümü bir kutuyu verir: satırı ve sütunu yaz. Başka bir düğümün her kutusuna bağlanabilir."),
 ('img', 'tableaux/{langue}/lire.png', "“price” değişkeni kılıcın fiyatını alır: 50"),
 ('h2', "Bütün tabloyu göstermek: bir dükkân", 'liste'),
 ('p', "**{N:Pour chaque ligne}** düğümü aynı şeyi her satır için yeniden yapar. “Shop” tablosu (Name, price) ve ekranın dışına konmuş, adı “row” olan bir {N:Texte} nesnesi gerekir: örnek odur."),
 ('img', 'tableaux_3.jpg', "Oyundaki sonuç: her ürüne bir satır yazı"),
 ('img', 'tableaux/{langue}/boutique.png', "Tam tarif"),
 ('ol', [
  "**{N:Pour chaque ligne}**: üstteki çıkış her ürün için bir kez çalışır.",
  "**{N:Créer une copie à}**: yazının bir kopyası. **{N:Numéro en cours}** × -1 onu her seferinde 1 metre aşağı koyar.",
  "**{N:L'objet concerné}** (kopya) için **{N:Modifier le texte}**: **{N:Élément en cours}** satırın adını verir, “Sword”.",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** fiyatını ekler.",
 ]),
 ('tip', "Tabloya bir ürün ekle: düğümlere dokunmadan dükkânda görünür."),
 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**Canavar eski değerlerinde kalıyor**: değişkenin adı sütununkiyle aynı değil ya da bu bir oyun değişkeni. **Nesnenin** değişkeni olmalı.",
  "**Hiçbir şey olmuyor ya da boş**: satırın adı tablodaki gibi yazılmamış. Boşluklara dikkat et.",
  "**Bütün satırlar aynı yerde**: hesabı X'e değil **Y**'ye bağla.",
  "**Oyun sırasında bir kutuyu değiştirmek istiyorum**: tablo oyun sırasında değişmez. Değeri bir değişkene kopyala ve değişkeni değiştir.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "**{N:Exemples}** içinde “Canavar defteri”ni aç: beş canavar rengi, boyu ve sesiyle bir tablodan çıkar. Şunu da oku: [Değişkenler](guide:variables)."),
]
