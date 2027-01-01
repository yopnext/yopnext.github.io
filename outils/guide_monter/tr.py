TITRE = "YopNext'te bir araca binmek ve inmek"
MENU = 'Bir araca binmek (3D)'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "YopNext'te karakterin yürür, bir arabaya ya da uçan motora biner, sürer ve sonra iner: işaretlenecek kutu, görünen sürücü, düğmeler ve düğümler."
DEPUIS = 'ℹ️ YopNext için, 319 numaralı sürümden itibaren. Ekran görüntüleri Fransızcadır.'
PIED = 'YopNext · Bir araca binmek (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Hiç düğüm olmadan', 'simple'),
 ('ol', [
  'Bir 3D sahnede **{N:+ Ajouter...}** düğmesine dokun ve **{N:Chevalier animé}** ekle, sonra **{N:Voiture}** ya da **{N:Moto volante}** ekle.',
  'Aracı seç. **{N:Réglages}** penceresinde, **{N:Comportement}** bölümünde **{N:Réglages...}** düğmesine dokun.',
  '**{N:On peut monter dedans}** kutusunu işaretle.',
  '**{N:▶  Jouer}** düğmesine dokun. Karakterini araca yaklaştır: **{N:Monter (véhicule)|Monter}** düğmesi belirir. Direksiyondayken **{N:Descendre (véhicule)|Descendre}** olur.',
 ]),
 ('img', 'monter_1.jpg', 'Kamyonun yanında: {N:Monter (véhicule)|Monter} düğmesi belirir'),
 ('p', 'Düğmeler ve kamera karakterden araca kendiliğinden geçer. İçinde kimse yokken araç park hâlinde, motoru kapalı bekler. Bilgisayarda: E tuşu.'),

 ('h2', 'Sürücüyü görmek', 'conducteur'),
 ('p', '**{N:Conducteur}** ayarında **{N:Caché}** (karakter aracın içinde kaybolur) ya da **{N:Visible}** (motor veya kart için, üstünde oturduğu görülür) seçilir.'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. Şövalye motorun üstünde oturuyor'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: karakteri koltuğunda yükseltir ya da alçaltır.',
  '**{N:Siège avant (m)}**: onu öne alır, eksi bir sayıyla geriye alır.',
 ]),
 ('tip', '3D modelinde adı `Sit` ile başlayan bir animasyon varsa karakterin oturur. Hazır gelen şövalyede var. Yoksa ayakta kalır.'),

 ('h2', 'Kendi düğmen', 'bouton'),
 ('p', "HUD sahnene bir **{N:Bouton d'action}** ekle ve **{N:Ce bouton fait}** bölümünde **{N:Monter / descendre (véhicule)|Monter / descendre}** seç. Hazır düğmenin yerine geçer."),
 ('p', 'Diğer düğmelerin yalnızca işe yaradıklarında görünür: direksiyonda pedallar, yayayken zıplama.'),

 ('h2', 'Düğümlerle', 'noeuds'),
 ('p', '**{N:Quand on monte / descend (3D)}** düğümü o anda istediğin şeyi başlatır: bir mesaj, bir ses, bir müzik.'),
 ('img', 'monter/{langue}/monte.png', 'Karakter arabaya binince bir mesaj'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: aracı seç, sonra **{N:On monte}** ya da **{N:On descend}** seç.',
  "**{N:Monter / descendre (3D)}**: bir karakteri bindirir ya da indirir. **{N:L'un ou l'autre}**: içindeyse iner, değilse biner.",
  '**{N:Si est dans un véhicule (3D)}**: iki çıkış, evet ve hayır. Örnek: bekçi, arabadaki oyuncuya saldırmaz.',
 ]),
 ('p', '**{N:Monter (de loin)}** ile karakter sahnenin öbür ucundan bile biner. Örnek: binmek için arabaya dokunmak.'),
 ('img', 'monter/{langue}/toucher.png', 'Binmek için arabaya dokunmak yeter'),

 ('h2', 'Çalışmıyorsa', 'souci'),
 ('ul', [
  '**Düğme yok**: daha çok yaklaş ve kutunun işaretli olduğuna bak.',
  '**Hâlâ düğme yok**: karakterin **{N:Personnage (joystick, saut)}** olarak ayarlanmalı, **{N:Commandes}** ayarı da **{N:Aucune}** olmamalı.',
  '**Araba bensiz gidiyor**: **{N:On peut monter dedans}** kutusu işaretli değil.',
  '**Park hâlindeki motorun sürücüsü duruyor**: eski bir sürümden kalma. Dosyasını **{N:Assets}** penceresinde sil, sonra motoru yeniden ekle.',
  "**2D'de bunların hiçbiri yok**: araçlar yalnızca 3D sahnede bulunur.",
 ]),

 ('h2', 'Daha ileri gitmek için', 'plus'),
 ('p', '**{N:Exemples}** bölümünde “Bir araca binmek” projesini aç: bir şövalye, bir kamyon ve bir uçan motor. Şunları da oku: [Araba yapmak](guide:voiture) ve [Uçan motor yapmak](guide:vaisseau).'),
]
