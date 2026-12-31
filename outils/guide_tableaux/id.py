"""Guide « tableaux » (YopNext), langue : id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Tabel data di YopNext"
MENU = "Tabel data"
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = "Simpan monster, senjata, atau harga toko dalam tabel, lalu pakai dalam game dengan node YopNext."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 304. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Tabel data"
BLOCS = [
 ('h2', "Gunanya apa", 'but'),
 ('p', "Tabel menyimpan informasi dengan rapi: satu baris per monster, satu kolom per sifat (nyawa, serangan...). Kamu mengubah angka di satu tempat saja, dan seluruh game mengikutinya. Sangat berguna untuk musuh, senjata, toko, atau kuis."),
 ('img', 'tableaux_1.jpg', "Contoh “Monster” dari YopNext: 5 monster, 7 kolom"),
 ('h2', "Membuat tabel", 'creer'),
 ('ol', [
  "Ketuk **{N:Outils}** → **{N:Tableaux de données...}**, lalu **{N:+ Nouveau tableau}**. Untuk latihan, ketuk **{N:Créer l'exemple « Monstres »}** saja.",
  "Ketuk **+** di kanan atas untuk menambah kolom. Beri nama dan jenis: **{N:Texte}**, **{N:Nombre}**, atau **{N:Oui / Non}**.",
  "Ketuk **{N:+ Ajouter une ligne}**, di bawah, untuk tiap monster atau barang.",
  "Ketuk satu kotak untuk menulis di dalamnya, lalu **{N:Terminé}** kalau semua sudah terisi.",
 ]),
 ('img', 'tableaux_2.jpg', "Mengetuk nama kolom: ubah nama dan jenisnya, atau hapus kolomnya"),
 ('tip', "Ketuk nama baris untuk menyalin, menaikkan, menurunkan, atau menghapusnya."),
 ('h2', "Memberi nilai pada monster", 'remplir'),
 ('p', "Cara termudah: satu node mengisi semua variabel objek sekaligus."),
 ('ol', [
  "Pilih monstermu dan beri variabel objek dengan **nama yang sama seperti kolomnya**: “life”, “attack”. Semuanya dijelaskan di [Variabel](guide:variables).",
  "Pasang node **{N:Remplir depuis le tableau}**: pilih monsternya, tabelnya, lalu tulis nama barisnya.",
 ]),
 ('img', 'tableaux/{langue}/remplir.png', "Monster mendapat nyawa dan serangan Orc: 30 dan 6"),
 ('tip', "Huruf besar dan tanda aksen tidak berpengaruh: kolom “Life” mengisi variabel “life”."),
 ('h2', "Monster acak", 'hasard'),
 ('p', "Selain nama, baris juga menerima nomor: 1 adalah yang pertama. Ketuk belah ketupat hijau di **{N:Ligne}** lalu sambungkan **{N:Nombre au hasard}**."),
 ('img', 'tableaux/{langue}/hasard.png', "Dengan 3 baris dalam tabel: angka 1 sampai 3"),
 ('h2', "Membaca satu kotak saja", 'lire'),
 ('p', "Node hijau **{N:Case du tableau}** memberi satu kotak: tulis baris dan kolomnya. Node ini bisa disambungkan ke kotak mana pun di node lain."),
 ('img', 'tableaux/{langue}/lire.png', "Variabel “price” mendapat harga pedang: 50"),
 ('h2', "Menampilkan seluruh tabel: sebuah toko", 'liste'),
 ('p', "Node **{N:Pour chaque ligne}** mengulang hal yang sama untuk tiap baris. Kamu perlu tabel “Shop” (Name, price) dan objek {N:Texte} bernama “row”, diletakkan di luar layar: itulah contohnya."),
 ('img', 'tableaux_3.jpg', "Hasilnya dalam game: satu baris teks per barang"),
 ('img', 'tableaux/{langue}/boutique.png', "Resep lengkapnya"),
 ('ol', [
  "**{N:Pour chaque ligne}**: keluaran atas berjalan sekali per barang.",
  "**{N:Créer une copie à}**: salinan teks. **{N:Numéro en cours}** × -1 menaruhnya 1 meter lebih rendah setiap kali.",
  "**{N:Modifier le texte}** untuk **{N:L'objet concerné}** (salinannya): **{N:Élément en cours}** memberi nama baris, “Sword”.",
  "**{N:Ajouter au texte}**: **{N:Case du tableau}** menambahkan harganya.",
 ]),
 ('tip', "Tambahkan barang ke tabel: barang itu muncul di toko tanpa menyentuh node."),
 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Monster tetap memakai nilai lama**: nama variabel tidak sama dengan nama kolom, atau itu variabel game. Harus variabel **milik objek**.",
  "**Tidak terjadi apa-apa, atau kosong**: nama baris tidak ditulis sama seperti di tabel. Perhatikan spasi.",
  "**Semua baris teks ada di tempat yang sama**: sambungkan hitungannya ke **Y**, bukan X.",
  "**Aku mau mengubah satu kotak saat bermain**: tabel tidak berubah selama permainan. Salin nilainya ke variabel, lalu ubah variabelnya.",
 ]),
 ('h2', "Lebih jauh", 'plus'),
 ('p', "Di **{N:Exemples}**, buka “Buku monster”: lima monster muncul dari tabel, dengan warna, ukuran, dan suaranya. Baca juga [Variabel](guide:variables)."),
]
