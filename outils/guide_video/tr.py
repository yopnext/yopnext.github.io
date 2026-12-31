"""Guide « video » (YopNext), langue : tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "YopNext ile oyununa video koymak"
MENU = "Video"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "Bir giriş, bir ara sahne ya da bir televizyon ekranı: YopNext'e video aktar, sahneye koy ve düğümlerle yönet."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 304 sürümünden itibaren. Ekran görüntüleri Fransızcadır."
PIED = "YopNext · Video"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Menüden önce bir giriş, iki bölüm arasında bir film sahnesi, dekorda bir televizyon: videoyu 2D sahneye resim gibi koyarsın, düğümler onu yönetir."),
 ('h2', "Videoyu aktarmak ve koymak", 'importer'),
 ('ol', [
  "**{N:Outils}** → **{N:Assets...}**, sonra **{N:Vidéos}** klasörüne dokun.",
  "**{N:Importer...}** düğmesine dokun ve dosyanı seç: MP4 ya da WebM, en fazla 50 MB.",
  "Videoya, sonra **{N:Placer}** düğmesine dokun: açık 2D sahneye gelir. Tutamaçlarıyla büyüt.",
 ]),
 ('h2', "Ayarlar", 'regler'),
 ('img', 'video_1.jpg', "{N:Réglages} içinde, {N:Apparence} bölümü: videonun ayarları"),
 ('ul', [
  "**{N:Vidéo}**: oynatılacak dosya.",
  "**{N:Jouer au démarrage}**: {N:Oui} = sahne başlayınca kendi başlar. {N:Non} = bir düğüm bekler.",
  "**{N:En boucle}**: durmadan baştan başlar. Televizyon ya da hareketli arka plan için iyi.",
  "**{N:Volume (%)}**: 0 = sessiz.",
 ]),
 ('tip', "Düzenleyicide ▶ işaretli karanlık bir ekran görürsün: bu normal, video yalnızca oyunda oynar. Biçimini korur: nesneninki farklıysa siyah şeritler çıkar."),
 ('h2', "Önce giriş, sonra oyun", 'intro'),
 ('p', "Yalnızca videonun olduğu, sarı çerçeveyi dolduran bir sahne yap. **{N:Jouer au démarrage}** {N:Oui}, **{N:En boucle}** {N:Non} olsun. Sonunda sahneyi değiştiriyoruz:"),
 ('img', 'video/{langue}/intro.png', "Video bitince oyun başlar"),
 ('p', "Onu daha önce görenleri düşün: küçük bir “Geç” düğmesi ekle."),
 ('img', 'video/{langue}/passer.png', "Girişi geçmek için bir düğme"),
 ('img', 'video_2.jpg', "Oyunda: video ekranı doldurur"),
 ('h2', "Videoyu düğümlerle yönetmek", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Oynatmak için bir düğme, duraklatmak için bir düğme"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était} ya da {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: görüntü kalır, ses susar.",
  "**{N:Arrêter la vidéo}**: duraklat ve başa dön.",
  "**{N:Quand la vidéo est finie}**: devamını başlatır. Döngüdeki bir video hiç bitmez.",
 ]),
 ('h2', "Bilmekte fayda var", 'savoir'),
 ('ul', [
  "Video 2D sahneye konur. 3D oyun sırasında göstermek için onu bir [HUD](guide:interface#hud) içine koy.",
  "Android'de ve web oyununda çalışır. **PC'de (Windows) henüz oynamaz.**",
  "Aynı anda dört video oynayabilir, daha fazlası olmaz.",
  "Video, bütün boyutunu oyununa ekler. 1280 × 720 fazlasıyla yeter.",
 ]),
 ('h2', "Çalışmazsa", 'souci'),
 ('ul', [
  "**Ekran siyah kalıyor**: cihaz bu dosyayı okuyamıyor. MP4'e (H.264) çevir, 1280 × 720.",
  "**Dosya reddediliyor**: 50 MB'tan büyük ya da MP4 veya WebM değil. .mov ya da .avi dosyası çevrilmeli.",
  "**Web oyununda ses yok**: tarayıcı, oyuncunun ekrana ilk kez dokunmasını bekler.",
  "**Sonunda hiçbir şey olmuyor**: **{N:En boucle}** {N:Oui} durumunda.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "**{N:Exemples}** içinde “Video denemesi”ni aç: dört düğme her düğümü gösterir. İki video arasında hikâye anlatmak için şunu da oku: [Novel modu](guide:novel)."),
]
