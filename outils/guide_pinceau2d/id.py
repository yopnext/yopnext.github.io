"""Guide « Peindre un décor (2D) » (YopNext), langue : id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Melukis dekor 2D di YopNext: kuas, persegi, dan penghapus"
MENU = "Melukis dekor (2D)"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Lukis dekor game 2D-mu dengan jari di YopNext: kuas, persegi, dan penghapus, kotak demi kotak. Setiap gambar bisa menjadi latar biasa, lantai padat, atau benda yang bisa diambil."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 315."
PIED = "YopNext · Melukis dekor (2D)"
BLOCS = [
 ('h2', "Apa gunanya", 'but'),
 ('p', "Daripada menaruh gambar satu per satu, kamu melukisnya dengan jari: lantai, dinding, atau sederet koin dalam satu gerakan. Dan kamu memilih apa yang bisa atau tidak bisa ditembus jagoan."),

 ('h2', "Membuka kuas", 'ouvrir'),
 ('img', 'pinceau2d_1.jpg', "Bilah di bawah: alat-alatnya, lalu gambar-gambarmu"),
 ('ol', [
  "Di scene 2D, sentuh **{N:+ Ajouter...}**, lalu **{N:Outils}**, **{N:Pinceau de décor}**, dan **{N:Ajouter}**.",
  "Kisi menyala dan sebuah bilah terbuka di bagian bawah layar.",
  "Sentuh sebuah gambar. Untuk menambah gambar baru, sentuh kotak pertama di bilah.",
 ]),
 ('tip', "Cara lain: jendela kisi punya tombol **{N:Peindre avec cette grille...}**. Untuk memilih ukuran kotak, baca [Kisi magnet (2D)](guide:grille-2d)."),

 ('h2', "Melukis, mengisi, menghapus", 'peindre'),
 ('img', 'pinceau2d_2.jpg', "Dinding batu digambar selama gerakan, dengan ukurannya dalam kotak"),
 ('ul', [
  "**{N:Pinceau}**: sentuh satu kotak, atau geser jari untuk mengisi beberapa kotak.",
  "**{N:Rectangle}**: geser dari satu sudut ke sudut lain, seluruh bagian dalamnya terisi.",
  "**{N:Gomme}**: geser di atas yang sudah dilukis untuk menghapusnya. Yang kamu taruh dengan cara lain tetap aman.",
  "**−** dan **+**: gambar besar, seperti pohon, bisa memakai beberapa kotak.",
 ]),
 ('tip', "Geser dengan dua jari untuk memindahkan tampilan, dan sentuh ↶ untuk membatalkan gerakan terakhir."),

 ('h2', "Latar, padat, atau objek?", 'choix'),
 ('p', "Sebelum melukis, pilih apa yang dilakukan gambar itu:"),
 ('ul', [
  "**{N:Décor}**: jagoan lewat di depannya, tidak ada yang menghalangi. Untuk pohon, semak, bunga.",
  "**{N:Solide}**: jagoan berjalan di atasnya dan terbentur olehnya. Untuk lantai atau dinding.",
  "**{N:Objet}**: setiap kotak menjadi objek sungguhan, untuk koin yang bisa diambil atau musuh. Atur yang pertama dengan baik (tag dan perilakunya): yang berikutnya adalah salinannya.",
 ]),
 ('p', "Saat bilah terbuka, yang padat diberi garis tepi oranye dan objek diberi garis ungu. Warna ini tidak pernah terlihat saat bermain. Setiap gambar mengingat pilihannya."),
 ('tip', "**Pilihan ini berlaku untuk gambar berikutnya yang akan kamu lukis.** Jika bata kamu ubah dari **{N:Décor}** ke **{N:Solide}**, bata yang sudah dilukis tidak berubah: bata yang baru yang akan padat. Untuk yang lama, baca [Mengubah yang sudah dilukis](guide:pinceau-2d#changer)."),

 ('h2', "Mengubah yang sudah dilukis", 'changer'),
 ('img', 'pinceau2d_3.jpg', "Bata pertama menjadi latar, dua lainnya tetap padat"),
 ('ol', [
  "Sentuh gambarnya di bilah, lalu **{N:Décor}**, **{N:Solide}**, atau **{N:Objet}**. Di scene belum ada yang berubah.",
  "Geser jari di atas bagian yang ingin diubah: hanya itu yang berubah.",
  "Atau sentuh **{N:Tout changer (%1)}**: semua bagian dengan gambar itu berubah. Angkanya menunjukkan berapa banyak.",
 ]),
 ('tip', "Perhatikan garis oranye: jika hilang, jagoan sekarang bisa menembus bagian itu."),

 ('h2', "Melukis dengan lembar gambar", 'planche'),
 ('p', "Lembar adalah satu gambar besar berisi banyak gambar kecil: lantai, pohon, rumah. YopNext memotongnya sendiri."),
 ('img', 'pinceau2d_4.jpg', "Pohon diambil utuh dari lembar, lalu dilukis di atas bata"),
 ('ol', [
  "Sentuh kotak **{N:Planche}** di bilah, lalu pilih gambarmu. Kamu juga bisa mengimpor gambar.",
  "Lembar terbuka di samping scene, atau di atas bilah jika layar dipegang tegak. Sentuh sebuah gambar: gambar itu diambil utuh, walaupun memakai beberapa petak, lalu masuk ke bilah.",
  "Langsung lukis di scene. Lembar tetap terbuka sampai kamu menyentuh tanda silangnya.",
 ]),
 ('img', 'pinceau2d_5.jpg', "Satu gerakan di atas tiga gambar: tiga gambar baru di bilah"),
 ('ul', [
  "**Geser di atas beberapa gambar**: masing-masing menjadi satu gambar di bilah. Untuk membuat satu gambar besar saja, sentuh **{N:En un seul bloc}**.",
  "**{N:Carreau}**: jika potongannya tidak pas, ubah ukurannya dengan − dan +. **{N:Écart}** dipakai saat ada ruang kosong di antara gambar.",
  "**{N:Enlever du bandeau}**: gambar yang dipilih keluar dari bilah.",
 ]),
 ('tip', "Petak yang penuh, seperti tanah, awalnya **{N:Solide}**; pohon atau bunga awalnya **{N:Décor}**. Kamu bisa memilih yang lain sebelum melukis."),

 ('h2', "Menyingkirkan bilah", 'bandeau'),
 ('ul', [
  "**Empat panah di kiri**: geser untuk memindahkan bilah. Satu sentuhan saja mengirimnya ke atas atau ke bawah layar.",
  "**Panah miring di kanan**: tarik untuk memperbesar bilah dan melihat lebih banyak gambar. Satu sentuhan saja juga bisa.",
  "**Segitiga**: bilah terlipat, supaya scene lebih terlihat.",
  "**Tanda silang**: bilah tertutup. Untuk melanjutkan nanti, sentuh **{N:Décor peint}** milikmu di scene, lalu **{N:Peindre...}** di pengaturannya.",
 ]),

 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Jagoan menembus lantai**: lantainya tidak punya garis oranye. Pilih gambarnya, sentuh **{N:Solide}**, lalu **{N:Tout changer (%1)}**.",
  "**Jagoan terbentur pohon**: ini kebalikannya, pilih **{N:Décor}** untuk pohon itu.",
  "**Jari memindahkan tampilan, bukan melukis**: tidak ada alat yang menyala. Sentuh **{N:Pinceau}**.",
  "**Koin tidak bisa diambil**: koin itu dilukis sebagai latar. Pilih **{N:Objet}**, lalu gunakan node **{N:Quand se touchent}**.",
 ]),
 ('p', "Di 3D, kisi punya kuasnya sendiri: baca [Membangun dengan kisi (3D)](guide:grille)."),
]
