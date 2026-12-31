"""Guide « terrain » (YopNext), langue : id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Membuat pemandangan 3D di YopNext"
MENU = "Medan 3D"
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = "Gunung, sungai, hutan: pahat, cat, dan tanami pemandangan 3D dengan jari di YopNext, lalu berjalan di atasnya dalam game."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 304. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Medan 3D"
BLOCS = [
 ('h2', "Gunanya apa", 'but'),
 ('p', "Dengan alat ini, kamu membuat tanah game 3D-mu dengan jari: gunung, lembah, jalan, hutan, danau. Kamu juga bisa mulai dari pemandangan siap pakai lalu mengubahnya."),
 ('h2', "Pemandangan pertamamu dalam 1 menit", 'ouvrir'),
 ('ol', [
  "Buka adegan 3D, lalu **{N:Outils}** → **{N:Terrain 3D...}**.",
  "Di tab **{N:Relief}**, pilih contoh dalam daftar di bawah **{N:Tout le terrain}**: **{N:Collines}**, **{N:Montagnes}**, **{N:Vallée et rivière}**, **{N:Îles}**, **{N:Dunes}**, atau **{N:Falaises}**.",
  "Ketuk **{N:Créer}**. Pemandangan muncul, sudah berwarna.",
 ]),
 ('img', 'terrain_1.jpg', "Tab {N:Relief}, dengan contoh {N:Montagnes}"),
 ('tip', "Satu jari melukis, dua jari menggerakkan tampilan. Tombol **{N:Vue}** untuk memutar dengan satu jari, **{N:Dessus}** menampilkan semuanya dari atas. **↶** membatalkan goresan terakhir."),
 ('h2', "Memahat tanah", 'relief'),
 ('p', "Pilih alat, lalu geser jari di tanah. Makin lama kamu menekan, makin kuat pengaruhnya:"),
 ('ul', [
  "**{N:Monter}** dan **{N:Creuser}**: bukit, lubang. Enam lingkaran kuning mengubah bentuk kuas.",
  "**{N:Aplatir}**: tempat datar untuk rumah atau jalan.",
  "**{N:Lisser}**: melembutkan lereng yang terlalu curam.",
  "**{N:Bosses}**: tanah tidak rata, lebih alami.",
  "**{N:Paliers}**: undakan besar.",
  "**{N:Taille}** dan **{N:Force}**: lebar kuas dan kekuatannya.",
 ]),
 ('p', "**{N:Plat}** meratakan semuanya, **{N:Tout lisser}** melembutkan seluruh pemandangan. **{N:Image → relief}** membuat relief dari gambar abu-abu di proyekmu: hitam = rendah, putih = tinggi."),
 ('tip', "Objek yang berdiri di tanah ikut naik dan turun."),
 ('h2', "Mengecat tanah", 'peinture'),
 ('img', 'terrain_2.jpg', "Tab {N:Peinture}: jalan tanah yang dilukis dengan jari"),
 ('p', "Ada empat lapisan. Ketuk satu lapisan, pilih gambarnya di bawah (rumput, tanah, batu, pasir, salju...), lalu lukis."),
 ('ul', [
  "**{N:Couleurs automatiques}**: YopNext mengecat sendiri menurut ketinggian dan kemiringan. Begitu kamu melukis sendiri, centangnya hilang.",
  "**{N:Remplir}**: memakai lapisan terpilih di mana-mana.",
  "**Gambarmu sendiri**: impor sebagai PNG di Assets, folder **{N:Images}**. Letaknya setelah gambar YopNext, dengan panah ▶.",
 ]),
 ('h2', "Menanam pohon dan batu", 'plantes'),
 ('img', 'terrain_3.jpg', "Tab {N:Plantes}: cemara, pohon, dan batu bercampur"),
 ('ol', [
  "Ketuk yang ingin kamu tanam. Boleh pilih beberapa, YopNext mencampurnya.",
  "Ketuk **{N:Planter}**, lalu geser jari di tanah. **{N:Densité}** mengatur rapatnya, **{N:Grandeur}** mengubah ukurannya.",
  "Untuk mencabut, ketuk **{N:Arracher}** lalu geser lagi di atasnya.",
 ]),
 ('tip', "Model 3D imporanmu juga ada di sana. Paling banyak 2 000 tanaman. Ini hanya hiasan: pemain menembusnya dan node tidak bisa memilihnya. Untuk pohon yang menghalangi, pasang objek sungguhan."),
 ('h2', "Menambah air", 'eau'),
 ('img', 'terrain_4.jpg', "Tab {N:Eau}: sebuah pulau, sebuah laguna"),
 ('p', "Centang **{N:Eau}**: air mengisi semua yang lebih rendah dari ketinggiannya. Untuk danau, gali lubang; untuk sungai, gali alur panjang."),
 ('ul', [
  "**{N:Hauteur}**: menaikkan atau menurunkan permukaan air.",
  "**{N:Lagon}**, **{N:Océan}**, **{N:Marais}**, **{N:Boue}**, **{N:Lave}**: warna siap pakai. **{N:Autre...}**: warna apa pun yang kamu mau.",
  "**{N:Opacité}** dan **{N:Vagues}**: dasar air terlihat atau tidak, dan gerakan air.",
 ]),
 ('h2', "Dalam game", 'jeu'),
 ('img', 'terrain_6.jpg', "Pemandangan dalam game"),
 ('p', "Tutup alat dengan tanda silang, lalu ketuk **{N:▶  Jouer}**: tanahnya sudah padat, tidak ada yang perlu diatur."),
 ('ul', [
  "**{N:Personnage (joystick, saut)}** berjalan di lereng, objek **{N:Tombe (gravité)}** menggelinding sampai bawah.",
  "Hiasan biasa di atas tanah juga mengikuti relief saat node menggerakkannya.",
  "Air tidak menghalangi dan tidak menenggelamkan. Agar sesuatu terjadi saat pemain masuk, pasang {N:Cube} di dalamnya dengan **{N:Décor (traversable)}**, opasitas 0, lalu pakai node **{N:Quand se touchent}**.",
 ]),
 ('h2', "Menyimpan dan memakai lagi pemandangan", 'maps'),
 ('img', 'terrain_5.jpg', "Tab {N:Réglages}: nama map, ukuran medan, dan tampilan"),
 ('p', "Di **{N:Réglages}**, tulis nama lalu ketuk **{N:Enregistrer}**: pemandanganmu disimpan di Assets, folder **{N:Maps 3D}**."),
 ('ul', [
  "**{N:Charger}**: memasang map tersimpan di adegan yang terbuka. Ini salinan: mengubah adegan tidak mengubah map.",
  "**{N:Taille du terrain}**: sisi 100, 200, atau 300 m. Makin besar, reliefnya makin kurang rinci.",
  "**{N:Partager}**, di Assets: mengirim map-mu ke orang lain, dia membukanya dengan **{N:Importer...}**.",
 ]),
 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Alatnya tidak terbuka**: perlu adegan 3D.",
  "**Game tersendat**: kurangi tanaman, dan hapus centang **{N:Ombres des plantes}** di **{N:Réglages}**.",
  "**Objek terkubur atau melayang**: pilih objeknya lalu ubah posisi **Y** (ketinggian).",
  "**Jariku menggerakkan tampilan, bukan melukis**: tombol **{N:Vue}** menyala, ketuk tombol itu.",
 ]),
 ('h2', "Lebih jauh", 'plus'),
 ('p', "Baca juga [Membangun dengan kisi](guide:grille), [Kamera adegan 3D](guide:camera-3d), dan [Membuat mobil](guide:voiture): mobilnya enak dikendarai di perbukitan."),
]
