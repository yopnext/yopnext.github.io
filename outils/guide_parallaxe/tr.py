"""Guide « Un décor en parallaxe » (YopNext), langue tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Paralaks arka plan"
MENU = "Paralaks arka plan"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te 2D arka plana derinlik katmak: dağlar bulanık ve yavaş hareket eder, zemin hızlı kayar. İki kaydırıcı, hiç düğüm yok."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 303 sürümünden itibaren."
PIED = "YopNext · Paralaks arka plan"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Tren penceresinden dışarı bak: ağaçlar hızla geçer, dağlar neredeyse hiç kıpırdamaz. **Paralaks** arka plan da aynısını yapar ve 2D oyunun hemen derinlik kazanır. Uzaktakileri biraz bulanıklaştırmak etkiyi güçlendirir."),
 ('img', 'parallaxe_1.jpg', "Aynı arka plan oyun sırasında: dağlar ve yapraklar bulanık, kahraman net"),
 ('h2', "1. Görselleri hazırlamak", 'images'),
 ('ol', [
  "Her katman için bir görsel gerekir: gökyüzü, dağlar, tepeler, zemin... Gökyüzü dışında görselin arkası saydam olmalı.",
  "Onları sahneye yerleştir, sonra **Z** ile sırala: en büyük sayı öndedir.",
  "Ekrandan daha geniş görseller kullan ya da iki kopyayı yan yana koy.",
 ]),
 ('h2', "2. Her katmanı ayarlamak", 'regler'),
 ('p', "Bir görsele dokun, sonra **{N:Réglages}** penceresinde **{N:Apparence}** bölümünü aç. Opaklığın altında iki kaydırıcı var:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = net görsel, 60 = çok bulanık. Sonuç sahnede hemen görünür.",
  "**{N:Défilement : %1 %}**: 0 = görsel zemin gibi kayar, 100 = gökyüzü gibi ekranda sabit durur. Oyun sırasında görünür.",
 ]),
 ('img', 'parallaxe_2.jpg', "Dağlar seçili: bulanıklık 8, kaydırma 85"),
 ('h2', "Başlangıç değerleri", 'valeurs'),
 ('table', ["Katman", "Bulanıklık", "Kaydırma"], [
  ["Gökyüzü", '0', '100'],
  ["Dağlar", '8', '85'],
  ["Tepeler", '4', '60'],
  ["Ağaçlar", '2', '30'],
  ["Zemin ve kahraman", '0', '0'],
  ["En öndeki yapraklar", '12', '0'],
 ]),
 ('tip', "Ne kadar uzaksa iki sayı da o kadar büyük olur. Sonra göz kararı ayarla."),
 ('h2', "3. Kamerayı hareket ettirmek", 'camera'),
 ('p', "Kamera hareket etmezse hiçbir şey kaymaz. **{N:Réglages de la scène...}** penceresini aç, **{N:Caméra}** sekmesinde **{N:Suivre l'objet}** için kahramanını seç. **{N:▶  Jouer}** düğmesine dokun ve ilerle."),
 ('h2', "Oyun sırasında bulanıklığı değiştirmek", 'noeuds'),
 ('p', "Kaydırıcılar başlangıç değerini verir. Oyun sırasında **{N:Flou de l'objet}** düğümü bulanıklığı, **{N:Défilement du décor}** düğümü kaydırmayı değiştirir. Oyunu durdurunca ayarların geri gelir."),
 ('tip', "Bir bulut hem kayabilir hem kendi kendine ilerleyebilir: ona yerçekimi 0 olan **{N:Patrouille}** hareketini ver."),
 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**Kaydırıcıları göremiyorum**: yalnızca 2D görsellerde vardır; şekil, metin, düğme veya 3D nesnede yoktur.",
  "**Kaydırma ayarı yok**: **{N:Fixé à l'écran}** işaretini kaldır.",
  "**Hiçbir şey kaymıyor**: kamera hareket etmiyor, 3. adıma bak.",
  "**Görselin kenarı görünüyor**: daha geniş bir görsel kullan ya da yanına bir kopya ekle.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "**{N:Exemples}** içindeki “Paralaks denemesi” örneğinde bu arka plan var. Diğer ayarlar [Nesne ayarları](guide:objet) ve [Sahne ayarları](guide:scene) sayfalarında."),
]
