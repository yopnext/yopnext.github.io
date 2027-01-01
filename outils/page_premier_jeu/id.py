"""Page pour débutants « Créer un jeu Android sans programmer », langue : id (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Membuat game Android tanpa coding: game pertamamu, langkah demi langkah"
MENU = "Buat game Android pertamamu"
SOUS_TITRE = "Tutorial untuk pemula · tidak perlu tahu apa-apa dulu · gratis"
DESCRIPTION = "Buat game Android kecil sungguhan tanpa menulis kode, langsung di tablet atau ponsel: pahlawan yang berlari dan melompat, koin, skor, lalu APK-mu sendiri."
DEPUIS = "Kita memakai **YopNext**, mesin game gratis yang dipasang di Android (versi 8 atau lebih baru) atau di PC Windows. [Unduh YopNext](accueil:essai)"
PIED = "YopNext · Buat game pertamamu"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "Game yang akan kamu buat: peri berlari, melompat, dan mengambil 3 koin"),
 ("p", "Ya, game Android bisa dibuat **tanpa bisa coding**, bahkan **tanpa komputer**. Di YopNext, kamu menaruh objek di sebuah adegan, lalu menghubungkan kartu-kartu kecil, yaitu **node**, untuk mengatakan apa yang terjadi: \"saat peri menyentuh koin, koin itu hilang\"."),
 ("p", "Di akhir halaman ini, kamu punya game kecil yang lengkap, yang bisa dipasang di ponselmu dan diberikan kepada teman-temanmu."),

 ("h2", "1. Membuat proyek", "projet"),
 ("ol", [
  "Pasang YopNext lewat [tombol unduh](accueil:essai), lalu buka.",
  "Ketuk **{N:+ Créer un projet...}** dan tulis nama game-mu.",
  "Biarkan **2D** dan **{N:Paysage (couché)}**, lalu ketuk **{N:Créer}**.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Proyek 2D baru"),
 ("p", "**Bingkai kuning** menunjukkan apa yang akan dilihat pemain. Pekerjaanmu tersimpan otomatis."),

 ("h2", "2. Menaruh tanah", "sol"),
 ("ol", [
  "Ketuk **{N:+ Ajouter...}**, lalu **{N:Formes de base}**, **{N:Carré}**, dan **{N:Ajouter}**.",
  "Di kanan, di **{N:Réglages}**, ketuk **rantai** kecil di samping **{N:Largeur, hauteur}** untuk mematikannya: lebar dan tinggi jadi bisa diatur terpisah.",
  "Tulis angka-angka ini: X = `0`, Y = `-4`, lebar = `16`, tinggi = `1`.",
  "Gulir sedikit ke bawah di **{N:Réglages}**, ketuk **{N:Couleur}**, dan pilih warna hijau.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "Tanah mengisi bagian bawah bingkai kuning"),
 ("tip", "Persegi sudah diatur ke **{N:Solide (ne bouge pas)}**: pahlawan bisa berjalan di atasnya. Jarak dihitung dalam meter, dan titik 0, 0 ada di tengah bingkai."),

 ("h2", "3. Menambahkan pahlawan", "heros"),
 ("ol", [
  "Ketuk **{N:+ Ajouter...}**, lalu **{N:Formes de base}**, **{N:Image}**, dan **{N:Ajouter}**. Sebuah bilah terbuka di bawah.",
  "Di menu bilah itu, pilih **{N:Images fournies}**, ketuk **{N:Lutin}**, lalu tutup bilah dengan tanda silang.",
  "Atur tempatnya: X = `-5`, Y = `-2.9`.",
  "Gulir ke bawah di **{N:Réglages}** sampai **{N:Comportement}**. Ketuk **{N:Tombe (gravité)}** dan pilih **{N:Personnage de plateforme}**.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Cukup satu pilihan, dan peri bisa berlari dan melompat"),
 ("p", "Ketuk **{N:▶  Jouer}**, di kanan atas. Tombol **<**, **>**, dan **{N:Saut}** sudah ada: perimu berlari dan melompat! Ketuk **{N:Arrêter}** untuk kembali."),
 ("tip", "Punya gambar sendiri? Pilih **{N:Mes images}** di menu yang sama."),

 ("h2", "4. Menambahkan tiga koin", "pieces"),
 ("ol", [
  "Tambahkan **{N:Pièce}**, dengan cara yang sama seperti peri.",
  "Di kotak **{N:Tag}**, paling atas di **{N:Réglages}**, tulis `coin`. Tag adalah label: ia memberi tahu game bahwa objek ini adalah koin.",
  "Atur lebarnya menjadi `1`, lalu atur tempatnya: X = `-1`, Y = `-2`.",
  "Ketuk **{N:Dupliquer}**: salinannya sudah punya tag yang sama. Tempatnya: X = `2`, Y = `-1.5`. Yang ini harus diambil dengan melompat.",
  "Ketuk **{N:Dupliquer}** sekali lagi: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "Ketiga koin punya tag yang sama: coin (yang ketiga tertutup jendela di kanan)"),

 ("h2", "5. Menampilkan skor", "score"),
 ("p", "Skor adalah angka yang harus diingat game. Kita menyimpannya di sebuah **variabel**: kotak yang punya nama."),
 ("ol", [
  "Di kiri, ketuk **{N:Variables...}**, lalu **{N:+ Variable}**.",
  "Tulis nama `score`, jangan ubah yang lain, dan ketuk **{N:Valider}**. Tutup jendelanya.",
  "Ketuk **{N:+ Ajouter...}**, lalu **{N:Textes}**, **{N:Texte}**, dan **{N:Ajouter}**. Taruh di atas: X = `0`, Y = `3.5`.",
  "Di kotak **{N:Le texte}**, tulis `Skor: {score}`.",
 ]),
 ("tip", "Selama permainan, `{score}` otomatis diganti dengan angkanya. Jangan lupa kurung kurawal { }."),

 ("h2", "6. Mengambil koin dengan 3 node", "noeuds"),
 ("p", "Di sinilah orang lain menulis kode. Kamu cukup menghubungkan tiga kartu. Ketuk **{N:Nœuds}**, di atas."),
 ("img", "premier_jeu/{langue}/5.jpg", "\"Saat peri menyentuh koin, hancurkan koin itu, lalu tambah 1 ke skor\""),
 ("ol", [
  "Ketuk tanda **+** besar, lalu **{N:Quand touche un tag}** di **{N:Événements}**. Di kartunya, pilih **{N:Lutin}**; ketuk kotak **{N:Tag}**, lalu **coin** di daftar, dan tutup dengan tanda silang.",
  "Letakkan jari di panah kecil di kanan kartu, tarik kabel ke kanan, dan lepaskan di tempat kosong. Menu terbuka: pilih **{N:Objets}**, lalu **{N:Détruire}**. Kedua kartu sudah terhubung!",
  "Di **{N:Détruire}**, pilih **{N:L'objet concerné}**: itulah koin yang baru saja disentuh.",
  "Tarik kabel dari **{N:Détruire}**: **{N:Variables}**, lalu **{N:Ajouter à variable}**. Kartu ini sudah menambah 1 ke **score**.",
 ]),
 ("p", "Ketuk **{N:▶  Jouer}**: koin menghilang dan skor naik."),

 ("h2", "7. Menampilkan \"Menang!\"", "gagne"),
 ("ol", [
  "Tarik kabel dari **{N:Ajouter à variable}**: **{N:Conditions}**, lalu **{N:Si variable}**.",
  "Biarkan **score** dan **{N:est au moins}**, dan ganti `0` dengan `3`.",
  "Tarik kabel dari keluaran **{N:oui}**: **{N:Affichage et sons}**, lalu **{N:Afficher}**. Tulis `Menang!` di kotaknya.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Jika skor minimal 3, tampilkan \"Menang!\""),

 ("h2", "8. Memberi langit biru", "ciel"),
 ("p", "Kembali ke **{N:Scène}**, lalu ketuk **{N:Réglages de la scène...}**, tab **{N:Ambiance}**, dan **{N:Changer}** di samping **{N:Fond pendant le jeu}**. Pilih warna biru."),
 ("img", "premier_jeu/{langue}/8.jpg", "Tiga koin: kamu menang!"),

 ("h2", "9. Membuat APK game-mu", "apk"),
 ("p", "**APK** adalah file yang memasang game di Android. YopNext membuatnya langsung di tablet atau ponselmu, tanpa komputer."),
 ("ol", [
  "Ketuk **{N:Projet}**, lalu **{N:Publier le jeu (APK, page web)...}**",
  "Periksa nama game dan ketuk **{N:Exporter le jeu en APK (Android)}**. Pilih tempat menyimpan file.",
  "Buka file itu untuk memasang game-mu. Android meminta izin: ini wajar untuk game yang tidak berasal dari Play Store.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "APK untuk Android, atau halaman web yang bisa dibuka di mana saja"),
 ("tip", "Bekerja di PC? APK dibuat dari perangkat Android: [pindahkan proyekmu dari satu ke yang lain](guide:pc#passer). PC bisa membuat game Windows (.exe) atau halaman web."),

 ("h2", "Pertanyaan umum", "questions"),
 ("ul", [
  "**Benar-benar gratis?** Ya, YopNext bisa diunduh gratis dan tidak berisi iklan.",
  "**Perlu komputer?** Tidak. Seluruh tutorial ini dikerjakan dengan jari, di tablet atau ponsel.",
  "**Bisa membuat game 3D?** Bisa, dengan node yang sama: di awal, pilih **3D**, bukan 2D.",
  "**Bagaimana memberikan game-ku kepada teman?** Kirim file APK-nya: ia tidak perlu YopNext untuk bermain.",
  "**Bisa menerbitkan game di Google Play?** Belum secara langsung: Google Play meminta format lain, AAB, yang belum dibuat YopNext. Kamu bisa membagikan APK atau halaman webnya.",
 ]),

 ("h2", "Lalu, apa berikutnya?", "suite"),
 ("ul", [
  "Tambahkan musuh, nyawa, level kedua, atau musik: setiap ide punya kartu mini di [Dasar-dasar dengan node](guide:bases).",
  "Lukis latar sungguhan dengan jari: [Melukis latar (2D)](guide:pinceau-2d).",
  "Atur kecepatan dan lompatan peri: [Perilaku sebuah objek](guide:comportement).",
  "Buka game yang sudah jadi dan lihat cara kerjanya: tab **{N:Exemples}**, di [layar awal](guide:accueil).",
 ]),
]
