TITRE = "YopNext'te sürülebilen uçan motor yapmak"
MENU = 'Uçan motor yapmak (3D)'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "YopNext'te yerin üstünde süzülen, yokuşları izleyen ve virajlarda yatan bir uçan motor ya da 3D araç: kumandalar, ayarlar, turbo ve düğümler."
DEPUIS = 'ℹ️ YopNext için, 318 numaralı sürümden itibaren. Ekran görüntüleri Fransızcadır.'
PIED = 'YopNext · Uçan motor yapmak (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Hazır motor', 'prete'),
 ('ol', [
  'Bir 3D sahnede **{N:+ Ajouter...}** düğmesine, sonra **{N:Moto volante}** seçeneğine dokun.',
  '**{N:▶  Jouer}** düğmesine dokun. **Tek bir düğüm olmadan** süzülür ve kamera onu izler.',
 ]),
 ('img', 'vaisseau_1.jpg', '“Çöl Motorları” oyunu, {N:Exemples} içinde açabilirsin'),

 ('h2', 'Sürmek', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: ilerler. **{N:Freiner}**: yavaşlar ama asla geri gitmez.',
  '**{N:Reculer}**: sıkışınca kurtulmak için ayrı bir düğme.',
  '**<** ve **>**: döner ve yatar. Parmağın düğmenin dışına kayarsa, kaldırana kadar dönmeye devam eder.',
  "PC'de: klavyenin ok tuşları.",
 ]),
 ('p', 'Yokuşları kendi kendine izler ve asla devrilmez. Çok dik bir uçurum onu durdurur.'),

 ('h2', 'Ayarlar', 'reglages'),
 ('p', 'Motoru seç. **{N:Réglages}** penceresinin **{N:Comportement}** bölümünde **{N:Réglages...}** düğmesine dokun.'),
 ('img', 'vaisseau_2.jpg', '{N:Vaisseau} hareket biçimi ve ayarları'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: yer ile motor arasındaki mesafe.',
  '**{N:Penche (°)}**: virajlarda ne kadar yattığı. 0 = düz kalır.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}** ve **{N:Freins}**: sayı ne kadar büyükse o kadar hızlı gider, kalkar ya da durur.',
  '**{N:Adhérence (%)}**: sayı ne kadar küçükse virajlarda o kadar yana kayar.',
 ]),
 ('tip', '**{N:Commandes}** arabadakiyle aynıdır: düğmeler, joystick ya da cihazı eğmek. [Araba yapmak](guide:voiture#reglages) yardımını oku.'),

 ('h2', 'Kendi 3D modelinle', 'modele'),
 ('p', 'Modelini içe aktar ve sahneye koy. **{N:Réglages}** penceresinin **{N:Comportement}** bölümünde **{N:Vaisseau}** seç. Motor, uzay gemisi, uçan halı... hepsi olur.'),

 ('h2', 'Turbo', 'turbo'),
 ('p', 'Piste bir nesne koy, örneğin bir ok, ve ona `turbo` etiketini ver. Sonra şu iki düğümü ekle:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'Motor bir oka değer: 1,3 saniye boyunca 45 km/s fazla hız'),
 ('p', '**{N:Turbo (véhicule 3D)}** düğümü arabayla da çalışır. Fren yapmak etkiyi keser.'),

 ('h2', 'Motoru düğümlerle yönetmek', 'commander'),
 ('p', '**{N:Commander le véhicule (3D)}** düğümü oyuncunun yerine sürer. Örnek: motor kalkmadan önce 3 saniye bekler.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Gerçek bir yarıştaki gibi durarak kalkış'),
 ('ul', [
  "**{N:L'arrêter}**: fren yapar ve artık yanıt vermez. **{N:Laisser conduire}**: kumanda yeniden oyuncuya geçer.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: bir film sahnesi ya da kendi sürücün için.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: yalnızca yön.',
  '**{N:Remettre sur la piste}**: pistin ortasına, duruyor ve doğru yöne bakar halde geri konur.',
 ]),
 ('att', 'Bir emir **{N:Laisser conduire}** seçilene kadar sürer. Oyuncu artık süremiyorsa eksik olan bu düğümdür.'),
 ('p', 'Karakterin motora binip inebilir de (sürüm 319): [Bir araca binmek](guide:monter) rehberini oku.'),

 ('h2', 'Çalışmıyorsa', 'souci'),
 ('ul', [
  '**{N:Vaisseau} listede yok**: yalnızca 3D sahnede vardır.',
  '**Gaza basınca geri gidiyor**: modelinin önü yanlış tarafta. Onu bir 3D programında çevir ya da başka bir model kullan.',
  '**Duvarın içinden geçiyor**: duvarı **{N:Solide (ne bouge pas)}** yap.',
  '**Turbo hiçbir şey yapmıyor**: nesnenin etiketi ile düğümdeki etiket aynı yazılmalı.',
 ]),

 ('h2', 'Daha ileri gitmek için', 'plus'),
 ('p', 'Rakip ekle: [Yarış yapmak](guide:course). Kendi düğmelerini çiz ve ekranın kenarlarına yapıştır: [Düğmeler ve arayüz](guide:interface#hud). Çölü çiz: [3D arazi](guide:terrain).'),
]
