"""Guide « La grille aimantée (2D) » (YopNext), langue : id. Mise en forme : voir outils/generer_site.py. Traduit par Claude, PAS RELU."""
TITRE = "Kisi magnet 2D di YopNext"
MENU = "Kisi magnet (2D)"
SOUS_TITRE = "Panduan · dengan tangkapan layar"
DESCRIPTION = "Tampilkan kisi di adegan 2D YopNext: platform, jebakan, dan latar menempel di petak, tepi ke tepi, tanpa celah. Ukuran, warna, dan titik mulai bisa diatur."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 310."
PIED = "YopNext · Kisi magnet (2D)"
BLOCS = [
 ('h2', "Untuk apa", 'but'),
 ('p', "Di adegan 2D, kisi magnet membantu menaruh objek lurus dan tepi ke tepi: platform, lantai, jebakan, peti. Selama permainan, kisi tidak pernah terlihat."),

 ('h2', "Menyalakan kisi", 'allumer'),
 ('img', 'grille2d_1.jpg', "Kisi menyala dengan jendelanya: tombol kisi berwarna biru"),
 ('ol', [
  "Buka adegan 2D dan ketuk tombol kisi di atas, di sebelah **{N:Déplacer}**. Tombol menjadi biru dan jendelanya terbuka.",
  "Ketuk sebuah objek untuk memilihnya. Jendela menunjukkan berapa petak yang dipakainya.",
  "Geser objek itu: ia menempel di petak terdekat.",
 ]),
 ('tip', "Menyalakan kisi tidak memindahkan apa pun. Tanda silang menutup jendela, tetapi kisi tetap menyala: ketuk tombol kisi untuk melihat jendelanya lagi, dan sekali lagi untuk mematikannya."),

 ('h2', "Menaruh, menduplikat, memperbesar", 'poser'),
 ('ul', [
  "**Menggeser**: tempat objek akan berada ditampilkan biru. Bagian bawahnya selalu berada di garis: peti kecil benar-benar menyentuh lantai.",
  "**{N:Dupliquer}**: salinannya berada tepat di sebelah, di tempat kosong pertama.",
  "**Menarik gagang**: tepinya berhenti di garis, tepi seberangnya tidak bergerak.",
  "**Menambah objek**: objek langsung muncul di dalam petak.",
 ]),
 ('img', 'grille2d_2.jpg', "Selama digeser, petaknya biru"),
 ('img', 'grille2d_3.jpg', "Platform yang diduplikat dua kali: tanpa celah"),

 ('h2', "Memilih ukuran petak", 'taille'),
 ('ul', [
  "**−** dan **+**, atau tulis angka di **{N:Cases (px)}**. 100 piksel adalah 1 meter: layar gim menjadi 16 × 9 petak.",
  "**{N:Comme l'objet}**: petak mengikuti ukuran objek yang dipilih.",
  "**{N:Coller l'objet}**: menaruh objek yang dipilih di petak terdekat. Berguna untuk level yang sudah dimulai.",
  "**{N:Voir}** dan **{N:Aimanter}** terpisah: kamu bisa melihat kisi tanpa objek menempel.",
 ]),
 ('tip', "Untuk mengisi satu level penuh dengan jari, baca [Melukis dekor (2D)](guide:pinceau-2d)."),

 ('h2', "Pengaturan lainnya", 'reglages'),
 ('img', 'grille2d_4.jpg', "Ketuk {N:Plus...} untuk melihat semuanya"),
 ('ul', [
  "**{N:Cases carrées}**: matikan untuk memilih lebar dan tinggi secara terpisah.",
  "**{N:Couleur}**, **{N:Visibilité}**, dan **{N:Épaisseur}**: agar kisi terlihat jelas di atas latarmu.",
  "**{N:Devant les objets}** atau **{N:Derrière les objets}**: tempat kisi digambar.",
  "**{N:Au centre}**: satu petak di tengah adegan, seperti petak node **{N:Placer sur la case}**. **{N:À l'objet}**: kisi mulai dari objek yang dipilih.",
  "**{N:Le dessin}**: ruang kosong di sekitar gambar diabaikan. **{N:Toute l'image}**: ikut dihitung.",
 ]),

 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Objek keluar dari petaknya**: ukurannya bukan kelipatan petak. Tarik gagang atau ketuk **{N:Comme l'objet}**.",
  "**Ada celah di antara dua gambar**: di **{N:Plus...}**, pilih **{N:Le dessin}**.",
  "**Hanya satu sisi yang pas saat diperbesar**: objek menjaga proporsinya. Matikan rantai di sebelah **{N:Largeur, hauteur}**.",
  "**Gagangnya tidak menempel**: objeknya diputar miring.",
 ]),
 ('p', "Di 3D, kisi juga punya lantai bertingkat, kuas, dan persegi panjang: baca [Membangun dengan kisi (3D)](guide:grille)."),
]
