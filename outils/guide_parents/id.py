"""Guide « Parents, enfants et groupes » (YopNext), langue id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Induk, anak, dan kelompok"
MENU = "Induk dan kelompok"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Di YopNext, sebuah objek bisa punya induk: pedang mengikuti sang jagoan, bilah nyawa mengikuti musuh. Kelompok merapikan daftar objek dan bisa disembunyikan atau dikunci dengan satu sentuhan."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 294."
PIED = "YopNext · Induk dan kelompok"
BLOCS = [

 ('h2', "Untuk apa", 'but'),
 ('p', "Sebuah **anak** mengikuti **induk**-nya: saat induk bergerak, berputar, membesar, atau berbalik, anaknya ikut melakukan hal yang sama. Ini cocok sekali untuk pedang di tangan jagoan, topi, bilah nyawa di atas musuh, atau api pesawat luar angkasa."),
 ('p', "Sebuah **kelompok** tidak menggerakkan apa pun: gunanya merapikan daftar objek, seperti sebuah map."),

 ('h2', "1. Memberi induk pada sebuah objek", 'parent'),
 ('p', "Ada dua cara, pilih yang kamu suka."),
 ('ul', [
  "**Lewat menu**: sentuh objeknya, buka **{N:Réglages}**, lalu bagian **{N:Place}**. Di paling bawah, menu **{N:Parent}** menampilkan objek-objek di adegan: sentuh objek yang harus menjadi induk.",
  "**Dengan menggeser**: di **{N:Objets de la scène}**, tahan jarimu sebentar pada sebuah baris, lalu geser baris itu ke objek yang harus menjadi induknya. Sebuah label kecil memberi tahu apa yang akan terjadi.",
 ]),
 ('img', 'parents_1.jpg', "\"Sol 2\" digeser ke \"Plateforme\": labelnya memberi tahu. Di kanan, menu {N:Parent}"),
 ('tip', "Salah? Sentuh **↶**: semuanya kembali seperti semula."),

 ('h2', "2. Membaca daftar objek", 'liste'),
 ('ul', [
  "Seorang anak ditulis di bawah induknya, agak menjorok ke kanan, dengan siku kecil **└**.",
  "Panah **▼** di depan sebuah induk melipat anak-anaknya, supaya hemat tempat. Sentuh lagi untuk melihatnya kembali.",
  "Seorang anak juga bisa punya anak sendiri.",
 ]),

 ('h2', "3. Melepas induk", 'enlever'),
 ('p', "Di menu **{N:Parent}**, pilih **{N:(aucun)}**. Atau geser baris si anak ke tempat kosong di daftar: labelnya bertuliskan **{N:libre}**."),
 ('img', 'parents_2.jpg', "Menu {N:Parent} terbuka: {N:(aucun)} melepas induknya"),

 ('h2', "4. Apa saja yang diikuti anak", 'suit'),
 ('ul', [
  "**Posisi**: ia berpindah bersama induknya.",
  "**Putaran**: ia berputar mengelilingi induknya.",
  "**Ukuran**: ia membesar dan mengecil bersama induknya.",
  "**Cermin** (di 2D): saat jagoan berbalik untuk pergi ke kiri, pedangnya pindah ke sisi yang lain.",
 ]),
 ('p', "Ini berlaku di editor dan selama permainan. Si anak tetap bebas: node-mu masih bisa menggerakkannya, ia hanya ikut terbawa juga oleh induknya."),
 ('tip', "**{N:Dupliquer}** pada sebuah induk juga menyalin anak-anaknya. Kalau kamu menghapus sebuah induk, anak-anaknya tidak ikut terhapus: mereka naik satu tingkat."),

 ('h2', "5. Merapikan dengan kelompok", 'groupes'),
 ('ul', [
  "Sentuh sebuah objek, lalu **{N:Nouveau groupe}**: objek itu masuk ke kelompok baru.",
  "Untuk menambah objek lain, geser barisnya ke judul kelompok, atau pilih kelompoknya di menu **{N:Groupe}** pada **{N:Réglages}**.",
  "Sentuh judul kelompok untuk mengganti namanya, atau **{N:Défaire}** untuk membubarkannya (objeknya tetap ada).",
  "Gambar mata dan gembok di judul menyembunyikan atau mengunci semua objek kelompok sekaligus.",
  "Panah **▼** melipat kelompok.",
 ]),

 ('h2', "Perlu diketahui", 'savoir'),
 ('ul', [
  "Sebuah objek tidak bisa menjadi induk dari induknya sendiri: YopNext tidak menawarkannya.",
  "Seorang anak tidak punya menu **{N:Groupe}**: ia disimpan bersama induknya.",
  "Cermin yang ikut induk berfungsi di 2D, dengan satu gambar atau serangkaian gambar.",
  "Kalau si anak juga bergerak dengan fisika (jatuh, menggelinding), ia ditarik oleh keduanya: sebaiknya pilih **{N:Décor (traversable)}** untuk seorang anak.",
 ]),

 ('h2', "Lebih lanjut", 'plus'),
 ('p', "Semua pengaturan jendela ini ada di [Pengaturan objek](guide:objet). Untuk objek dari beberapa bagian yang dipakai berulang kali, lihat [Membuat prefab](guide:prefab)."),
]
