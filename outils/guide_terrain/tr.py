"""Guide « terrain » (YopNext), langue : tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "YopNext'te 3D manzara yapmak"
MENU = "3D arazi"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "Dağlar, nehirler, ormanlar: YopNext'te parmağınla bir 3D manzarayı şekillendir, boya, ağaçlandır, sonra oyunda üzerinde yürü."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 304 sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · 3D arazi"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Bu araçla 3D oyununun zeminini parmağınla yaparsın: dağlar, vadiler, yollar, ormanlar, göller. Hazır bir manzarayla başlayıp onu değiştirebilirsin de."),
 ('h2', "1 dakikada ilk manzaran", 'ouvrir'),
 ('ol', [
  "Bir 3D sahne aç, sonra **{N:Outils}** → **{N:Terrain 3D...}**.",
  "**{N:Relief}** sekmesinde, **{N:Tout le terrain}** altındaki listeden bir örnek seç: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}** veya **{N:Falaises}**.",
  "**{N:Créer}** düğmesine dokun. Manzara renkli olarak gelir.",
 ]),
 ('img', 'terrain_1.jpg', "{N:Relief} sekmesi, {N:Montagnes} örneğiyle"),
 ('tip', "Bir parmak boyar, iki parmak görünümü oynatır. **{N:Vue}** düğmesiyle tek parmakla dönersin, **{N:Dessus}** her şeyi yukarıdan gösterir. **↶** son çizgiyi geri alır."),
 ('h2', "Zemini şekillendirmek", 'relief'),
 ('p', "Bir araç seç, sonra parmağını zeminde kaydır. Ne kadar uzun basarsan o kadar etkiler:"),
 ('ul', [
  "**{N:Monter}** ve **{N:Creuser}**: bir tepe, bir çukur. Altı sarı daire fırçanın şeklini değiştirir.",
  "**{N:Aplatir}**: ev ya da yol koymak için düz bir yer.",
  "**{N:Lisser}**: fazla dik yamaçları yumuşatır.",
  "**{N:Bosses}**: engebeli, daha doğal bir zemin.",
  "**{N:Paliers}**: büyük basamaklar.",
  "**{N:Taille}** ve **{N:Force}**: fırçanın genişliği ve gücü.",
 ]),
 ('p', "**{N:Plat}** her şeyi düzler, **{N:Tout lisser}** bütün manzarayı yumuşatır. **{N:Image → relief}** kabartmayı projendeki gri bir resimden yapar: siyah = alçak, beyaz = yüksek."),
 ('tip', "Zemindeki nesneler onunla birlikte yükselir ve alçalır."),
 ('h2', "Zemini boyamak", 'peinture'),
 ('img', 'terrain_2.jpg', "{N:Peinture} sekmesi: parmakla boyanmış bir toprak yol"),
 ('p', "Dört katmanın var. Bir katmana dokun, altından resmini seç (çimen, toprak, kaya, kum, kar...), sonra boya."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext yüksekliğe ve eğime göre kendisi boyar. Elle boyar boyamaz kutunun işareti kalkar.",
  "**{N:Remplir}**: seçilen katmanı her yere koyar.",
  "**Kendi resimlerin**: PNG olarak Assets'te **{N:Images}** klasörüne aktar. YopNext'inkilerden sonra, ▶ okuyla gelirler.",
 ]),
 ('h2', "Ağaç ve kaya dikmek", 'plantes'),
 ('img', 'terrain_3.jpg', "{N:Plantes} sekmesi: çamlar, ağaçlar ve kayalar karışık"),
 ('ol', [
  "Dikmek istediğine dokun. Birkaç tane seçebilirsin, YopNext onları karıştırır.",
  "**{N:Planter}** düğmesine dokun, sonra parmağını zeminde kaydır. **{N:Densité}** sıklığını, **{N:Grandeur}** boyunu değiştirir.",
  "Kaldırmak için **{N:Arracher}** düğmesine dokun ve üzerlerinden tekrar geç.",
 ]),
 ('tip', "İçe aktardığın 3D modeller de orada. En fazla 2 000 bitki olabilir. Bunlar süstür: oyuncu içlerinden geçer ve bir düğüm onları seçemez. Yolu kapatan bir ağaç için gerçek bir nesne koy."),
 ('h2', "Su eklemek", 'eau'),
 ('img', 'terrain_4.jpg', "{N:Eau} sekmesi: bir ada, bir lagün"),
 ('p', "**{N:Eau}** kutusunu işaretle: su, yüksekliğinin altında kalan her yeri doldurur. Göl için çukur kaz, nehir için uzun bir oluk."),
 ('ul', [
  "**{N:Hauteur}**: su seviyesini yükseltir ya da alçaltır.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: hazır renkler. **{N:Autre...}**: istediğin renk.",
  "**{N:Opacité}** ve **{N:Vagues}**: dibin görünüp görünmemesi ve suyun hareketi.",
 ]),
 ('h2', "Oyunda", 'jeu'),
 ('img', 'terrain_6.jpg', "Oyundaki manzara"),
 ('p', "Aracı çarpıyla kapat, sonra **{N:▶  Jouer}** düğmesine dokun: arazi zaten katıdır, ayarlanacak bir şey yok."),
 ('ul', [
  "**{N:Personnage (joystick, saut)}** yamaçlarda yürür, **{N:Tombe (gravité)}** olan bir nesne en aşağıya yuvarlanır.",
  "Zemindeki basit bir süs de bir düğüm onu oynattığında kabartmayı izler.",
  "Su yolu kapatmaz ve kimseyi boğmaz. Oyuncu suya girince bir şey olsun istiyorsan içine bir {N:Cube} koy: **{N:Décor (traversable)}**, opaklık 0; sonra **{N:Quand se touchent}** düğümünü kullan.",
 ]),
 ('h2', "Manzarayı saklamak ve yeniden kullanmak", 'maps'),
 ('img', 'terrain_5.jpg', "{N:Réglages} sekmesi: harita adı, arazi boyu ve görünümler"),
 ('p', "**{N:Réglages}** içinde bir ad yaz ve **{N:Enregistrer}** düğmesine dokun: manzaran Assets'te **{N:Maps 3D}** klasörüne girer."),
 ('ul', [
  "**{N:Charger}**: kayıtlı bir haritayı açık sahneye koyar. Bu bir kopyadır: sahneyi değiştirmek haritayı değiştirmez.",
  "**{N:Taille du terrain}**: kenarı 100, 200 ya da 300 m. Büyüdükçe kabartmanın ayrıntısı azalır.",
  "**{N:Partager}**, Assets'te: haritanı birine gönderir, o da **{N:Importer...}** ile açar.",
 ]),
 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**Araç açılmıyor**: bir 3D sahne gerekir.",
  "**Oyun takılıyor**: daha az bitki koy ve **{N:Réglages}** içinde **{N:Ombres des plantes}** işaretini kaldır.",
  "**Bir nesne gömülü ya da havada**: onu seç ve **Y** konumunu (yükseklik) değiştir.",
  "**Parmağım boyamak yerine görünümü oynatıyor**: **{N:Vue}** düğmesi açık, ona dokun.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "Şunları da oku: [Izgarayla yapmak](guide:grille), [3D sahnenin kamerası](guide:camera-3d) ve [Araba yapmak](guide:voiture): tepelerde çok güzel gider."),
]
