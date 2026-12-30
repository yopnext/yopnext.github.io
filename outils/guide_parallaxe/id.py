"""Guide « Un décor en parallaxe » (YopNext), langue id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Latar dengan efek paralaks"
MENU = "Latar paralaks"
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = "Memberi kedalaman pada latar 2D di YopNext: gunung buram dan bergerak pelan, tanah bergulir cepat. Dua penggeser, tanpa node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 303."
PIED = "YopNext · Latar paralaks"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Lihat ke luar jendela kereta: pohon lewat dengan cepat, gunung hampir tidak bergerak. Latar **paralaks** melakukan hal yang sama, dan game 2D-mu langsung terasa dalam. Sedikit buram pada benda yang jauh memperkuat efeknya."),
 ('img', 'parallaxe_1.jpg', "Latar yang sama saat bermain: gunung dan daun buram, pahlawan tetap tajam"),
 ('h2', "1. Menyiapkan gambar", 'images'),
 ('ol', [
  "Perlu satu gambar untuk tiap lapisan: langit, gunung, bukit, tanah... Kecuali langit, latar gambarnya harus transparan.",
  "Letakkan di adegan, lalu urutkan dengan **Z**: angka terbesar ada di depan.",
  "Pakai gambar yang lebih lebar dari layar, atau letakkan dua salinan berdampingan.",
 ]),
 ('h2', "2. Mengatur tiap lapisan", 'regler'),
 ('p', "Ketuk sebuah gambar, lalu buka **{N:Réglages}**, bagian **{N:Apparence}**. Di bawah opasitas ada dua penggeser:"),
 ('ul', [
  "**{N:Flou : %1}**: 0 = gambar tajam, 60 = sangat buram. Hasilnya langsung terlihat di adegan.",
  "**{N:Défilement : %1 %}**: 0 = gambar bergulir seperti tanah, 100 = diam di layar, seperti langit. Terlihat saat bermain.",
 ]),
 ('img', 'parallaxe_2.jpg', "Gunung sedang dipilih: buram 8, gulir 85"),
 ('h2', "Nilai untuk memulai", 'valeurs'),
 ('table', ["Lapisan", "Buram", "Gulir"], [
  ["Langit", '0', '100'],
  ["Gunung", '8', '85'],
  ["Bukit", '4', '60'],
  ["Pohon", '2', '30'],
  ["Tanah dan pahlawan", '0', '0'],
  ["Daun paling depan", '12', '0'],
 ]),
 ('tip', "Makin jauh, makin besar kedua angkanya. Setelah itu, atur dengan melihat hasilnya."),
 ('h2', "3. Membuat kamera bergerak", 'camera'),
 ('p', "Kalau kamera tidak bergerak, tidak ada yang bergulir. Buka **{N:Réglages de la scène...}**, tab **{N:Caméra}**, lalu pilih pahlawanmu di **{N:Suivre l'objet}**. Ketuk **{N:▶  Jouer}** dan majulah."),
 ('h2', "Mengubah buram saat bermain", 'noeuds'),
 ('p', "Penggeser memberi nilai awal. Saat bermain, node **{N:Flou de l'objet}** mengubah buram, dan node **{N:Défilement du décor}** mengubah guliran. Saat game dihentikan, pengaturanmu kembali."),
 ('tip', "Awan bisa bergulir dan maju sendiri: beri cara bergerak **{N:Patrouille}** dengan gravitasi 0."),
 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Penggesernya tidak terlihat**: hanya ada untuk gambar 2D, bukan untuk bentuk, teks, tombol, atau objek 3D.",
  "**Penggeser gulir tidak ada**: hapus centang **{N:Fixé à l'écran}**.",
  "**Tidak ada yang bergulir**: kamera tidak bergerak, lihat langkah 3.",
  "**Tepi gambar terlihat**: pakai gambar yang lebih lebar, atau tambahkan salinan di sampingnya.",
 ]),
 ('h2', "Lebih jauh", 'plus'),
 ('p', "Contoh “Uji coba paralaks”, di **{N:Exemples}**, berisi latar ini. Pengaturan lainnya ada di [Pengaturan objek](guide:objet) dan [Pengaturan adegan](guide:scene)."),
]
