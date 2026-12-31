"""Guide « Zone à plusieurs points » (YopNext), langue id. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Menggambar zona banyak titik'
MENU = 'Zona banyak titik'
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = 'Di YopNext, gambar dengan jari tembok tak terlihat, tepi danau, atau batas levelmu: dilarang masuk, dilarang keluar, atau hanya mendeteksi. Dan satu tombol menunjukkan semua yang menghalangi di adegan.'
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 307."
PIED = 'YopNext · Zona banyak titik'
BLOCS = [
 ('h2', 'Untuk apa', 'but'),
 ('p', 'Tembok tak terlihat, tepi danau, tebing, batas seluruh levelmu: **zona banyak titik** digambar dengan jari, langsung di adegan, dengan bentuk apa pun. Zona ini tidak terlihat saat permainan.'),
 ('h2', '1. Menggambar zona', 'dessiner'),
 ('ol', ['Di adegan 2D, ketuk **{N:+ Ajouter...}**, lalu **{N:Zone à plusieurs points}**.', 'Sebuah persegi panjang dengan 4 titik muncul di tengah layar: geser titik-titiknya untuk membuat bentukmu.', 'Lebih suka mulai dari nol? Ketuk **{N:Tout effacer}**, lalu adegan: setiap ketukan menaruh satu titik, dan mengetuk titik pertama menutup garis tepi.']),
 ('img', 'zone_points_0.jpg', 'Zona muncul sebagai persegi panjang: tinggal geser titik-titiknya'),
 ('tip', 'Dengan dua jari kamu menggeser tampilan tanpa menaruh titik.'),
 ('h2', '2. Memilih apa yang dilakukannya', 'sorte'),
 ('ul', ["**{N:Interdit d'entrer}** (merah): tidak ada yang bisa masuk. Untuk tembok, batu, danau.", '**{N:Interdit de sortir}** (biru): yang ada di dalam tidak bisa keluar lagi. Untuk batas level atau arena.', '**{N:Ne bloque pas}** (hijau): bisa dilewati, tetapi ia tahu kapan disentuh.']),
 ('img', 'zone_points_3.jpg', '{N:Interdit de sortir}: bayangan ada di sisi yang tidak bisa didatangi'),
 ('h2', '3. Mengubah bentuk', 'changer'),
 ('ul', ['Geser sebuah titik untuk memindahkannya.', 'Geser tanda **+** kecil untuk menambah titik di situ.', 'Ketuk sebuah titik (menjadi putih), lalu **{N:Enlever le point}**.', 'Salah? Panah **↶** dan **↷** di bagian atas layar.', '**{N:Fini}** menyimpan zona. Untuk kembali: ketuk zonanya, lalu **{N:Modifier les points...}** di jendela **{N:Réglages}**.']),
 ('img', 'zone_points_2.jpg', 'Tanda + kecil menambah titik; titik putih adalah yang baru disentuh'),
 ('att', 'Jika garis tepi bersilangan, YopNext memperingatkan dengan warna oranye: selama bersilangan, zona tidak menghalangi apa pun.'),
 ('h2', '4. Bereaksi saat disentuh', 'noeuds'),
 ('p', 'Node **{N:Quand se touchent}** bekerja dengan ketiga jenis: pilih pahlawanmu dan zonanya. Dengan **{N:Interdit de sortir}**, node ini menyala saat pahlawan sampai di tepi.'),
 ('h2', '5. Melihat apa yang menghalangi', 'voir'),
 ('p', 'Pahlawanmu berhenti tanpa sebab? Di bilah atas, ketuk tombol bergambar tembok bata kecil: semua yang menghentikan karakter diberi garis merah, termasuk yang tak terlihat atau transparan. Ketuk lagi untuk mematikannya.'),
 ('img', 'zone_points_4.jpg', 'Merah: semua yang padat di adegan'),
 ('h2', 'Perlu diketahui', 'savoir'),
 ('ul', ['Zona adalah objek di daftar: kamu bisa memindahkan, memperbesar, memutar, dan menggandakannya.', 'Untuk memilihnya dengan jari, ketuk gambarnya: bagian dalam, atau tepinya untuk **{N:Interdit de sortir}**.', 'Hanya di adegan 2D.']),
 ('h2', 'Lebih lanjut', 'plus'),
 ('p', 'Untuk bentuk satu gambar saja, atur [area kontak](guide:zone)-nya. Cara bergerak: [perilaku](guide:comportement).'),
]
