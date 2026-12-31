"""Guide « Parcours » (YopNext), langue id. Mise en forme : voir outils/generer_site.py."""
TITRE = 'Menggambar jalan musuh'
MENU = 'Membuat lintasan'
SOUS_TITRE = 'Panduan · dengan gambar'
DESCRIPTION = 'Di YopNext, gambar dengan jari jalan yang diikuti musuh, mobil, atau penjaga: belokan, persimpangan, jeda. Node “Ikuti rute” mengerjakan sisanya.'
RETOUR = '← Yop2D'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 309.'
PIED = 'YopNext · Membuat lintasan'
BLOCS = [
 ('h2', 'Untuk apa', 'but'),
 ('p', 'Monster yang berjalan ke istanamu, penjaga yang berpatroli, kereta di atas rel: kamu menggambar **lintasan** dengan jari di adegan, dan objekmu mengikutinya sendiri. Lintasan tidak terlihat saat bermain.'),
 ('h2', '1. Menggambar jalan', 'dessiner'),
 ('ol', ['Di adegan 2D, ketuk **{N:+ Ajouter...}**, lalu **{N:Créer un parcours}**.', 'Jalan dengan 3 titik sudah ada. Ketuk adegan: jalan berlanjut sampai jarimu.', 'Seret titik untuk memindahkannya, atau **+** kecil untuk menambah titik di tengah.']),
 ('img', 'parcours_1.jpg', 'Jalan datang dengan 3 titik: hijau titik mulai, merah titik akhir'),
 ('h2', '2. Membuat persimpangan', 'carrefour'),
 ('ol', ['Ketuk sebuah titik: **panah biru** muncul di sampingnya.', 'Tarik panah itu ke tempat kosong: muncul jalan keluar kedua. Tarik ke titik lain: keduanya terhubung.', 'Titik itu menjadi belah ketupat, dan jendela menanyakan cara memilih jalan keluar.']),
 ('ul', ['**{N:Au hasard}**: atur peluang tiap jalan keluar dengan − dan +.', '**{N:Chacun son tour}**: yang pertama mengambil jalan 1, berikutnya jalan 2, dan seterusnya.', '**{N:Selon une variable}**: variabel bernilai 1, jalan 1; bernilai 2, jalan 2. Berguna untuk wesel rel.']),
 ('img', 'parcours_2.jpg', 'Persimpangan dengan dua jalan keluar: belah ketupat adalah titik yang dipilih'),
 ('h2', '3. Mengatur jalan', 'regler'),
 ('ul', ['**{N:Attendre ici}**: objek berhenti beberapa detik di titik ini.', '**{N:Départ ici}**: jalan dimulai dari titik ini.', '**{N:Enlever le point}**: titik tetangganya tersambung.', '**{N:Virages arrondis}**: objek berbelok halus, tidak mendadak.', '**{N:Voir passer}**: lingkaran kecil melewati jalan, tanpa menjalankan game.', '**{N:Fini}** menyimpan lintasan. Untuk kembali: ketuk lintasan, lalu **{N:Modifier le parcours...}** di jendela **{N:Réglages}**.']),
 ('img', 'parcours_3.jpg', '**{N:Voir passer}**, dengan belokan halus'),
 ('h2', '4. Membuat objek mengikutinya', 'suivre'),
 ('ol', ['Di node, tambahkan **{N:Suivre le parcours}** setelah peristiwa pilihanmu.', 'Pilih objek, lalu lintasannya: yang pertama di adegan sudah terpilih.', 'Jalankan game: objek pindah ke titik mulai dan berangkat.']),
 ('ul', ['Di ujung: **{N:Une fois}** berhenti, **{N:En boucle}** mulai lagi, **{N:Aller-retour}** berjalan balik.', 'Jika banyak: **{N:En file}**, **{N:Chacun sa voie}** berdampingan, atau **{N:Ils se dépassent}** saat ada yang lebih cepat.', 'Gambarnya: **{N:Image retournée}** saat ke kiri, atau **{N:Image qui tourne}** untuk mobil dilihat dari atas.']),
 ('img', 'parcours_4.jpg', 'Node: objek, lintasan, apa yang dilakukan di ujung, kecepatannya'),
 ('h2', '5. Saat tiba', 'arrivee'),
 ('p', 'Node **{N:Quand arrive au bout du chemin}** berjalan setiap kali tiba: misalnya kurangi satu nyawa, lalu hancurkan musuh. Untuk gelombang monster, buat salinan dengan **{N:Faire apparaître}**, lalu suruh tiap salinan mengikuti lintasan.'),
 ('h2', '6. Memakainya di adegan lain', 'autre-scene'),
 ('p', '**{N:Fini}** juga menyimpan lintasan di file proyek: **{N:Assets...}**, folder **{N:Parcours}**. Di sana kamu bisa mengganti namanya, menduplikasi, atau menghapusnya.'),
 ('ul', ['Buka adegan lain, lalu **{N:Assets...}**, folder **{N:Parcours}**: pilih lintasan dan ketuk **{N:Placer}**.', 'Ini **salinan**: mengubahnya tidak mengubah lintasan di adegan pertama.', '**{N:Modifier}** membuka gambarnya lagi, jika lintasan itu ada di adegan yang terbuka.']),
 ('img', 'parcours_5.jpg', 'Folder lintasan, dengan gambar kecil tiap jalan'),
 ('h2', 'Perlu diketahui', 'savoir'),
 ('ul', ['Jalan yang kembali ke titik mulai berputar tanpa henti: tidak ada titik akhir.', '**{N:Course (en boucle)}** bekerja pada jalan yang melingkar, tanpa persimpangan.', 'Lintasan adalah objek dalam daftar: bisa dipindah, diperbesar, atau diduplikasi.', 'Hanya di adegan 2D. Di 3D, pakai **{N:Étapes par tag}**: objek dengan tag yang sama menjadi tahapannya.']),
 ('h2', 'Lebih lanjut', 'plus'),
 ('p', 'Untuk menahan karaktermu: [zona banyak titik](guide:zone-points). Cara bergerak lainnya: [perilaku](guide:comportement).'),
]
