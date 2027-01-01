TITRE = 'Naik dan turun dari kendaraan di YopNext'
MENU = 'Naik ke kendaraan (3D)'
SOUS_TITRE = 'Panduan · dengan tangkapan layar'
DESCRIPTION = 'Karaktermu berjalan, naik ke mobil atau motor terbang, mengemudi, lalu turun lagi di YopNext: kotak yang dicentang, pengemudi yang terlihat, tombol, dan node.'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 319. Tangkapan layar dalam bahasa Prancis.'
PIED = 'YopNext · Naik ke kendaraan (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Tanpa satu node pun', 'simple'),
 ('ol', [
  'Di adegan 3D, sentuh **{N:+ Ajouter...}** lalu tambahkan **{N:Chevalier animé}**, kemudian **{N:Voiture}** atau **{N:Moto volante}**.',
  'Pilih kendaraannya. Di **{N:Réglages}**, bagian **{N:Comportement}**, sentuh **{N:Réglages...}**.',
  'Centang **{N:On peut monter dedans}**.',
  'Sentuh **{N:▶  Jouer}**. Dekatkan karaktermu ke kendaraan: tombol **{N:Monter (véhicule)|Monter}** muncul. Saat mengemudi, tombol itu menjadi **{N:Descendre (véhicule)|Descendre}**.',
 ]),
 ('img', 'monter_1.jpg', 'Di samping truk: tombol {N:Monter (véhicule)|Monter} muncul'),
 ('p', 'Tombol dan kamera berpindah sendiri dari karakter ke kendaraan. Selama tidak ada orang di dalamnya, kendaraan menunggu terparkir dengan mesin mati. Di PC: tombol E.'),

 ('h2', 'Melihat pengemudinya', 'conducteur'),
 ('p', 'Pengaturan **{N:Conducteur}** menawarkan **{N:Caché}** (karakter menghilang di dalam kendaraan) atau **{N:Visible}** (karakter terlihat duduk di atasnya, untuk motor atau kart).'),
 ('img', 'monter_2.jpg', '{N:Conducteur}: {N:Visible}. Sang ksatria duduk di motor'),
 ('ul', [
  '**{N:Hauteur siège (m)}**: menaikkan atau menurunkan karakter di kursinya.',
  '**{N:Siège avant (m)}**: memajukannya, atau memundurkannya dengan angka negatif.',
 ]),
 ('tip', 'Karaktermu duduk jika model 3D-nya punya animasi yang namanya diawali `Sit`. Ksatria bawaan memilikinya. Jika tidak, karakter tetap berdiri.'),

 ('h2', 'Tombolmu sendiri', 'bouton'),
 ('p', "Di adegan HUD, tambahkan **{N:Bouton d'action}** lalu pilih **{N:Monter / descendre (véhicule)|Monter / descendre}** di **{N:Ce bouton fait}**. Tombol ini menggantikan tombol bawaan."),
 ('p', 'Tombol lainnya hanya muncul saat berguna: pedal saat mengemudi, lompat saat berjalan kaki.'),

 ('h2', 'Dengan node', 'noeuds'),
 ('p', 'Node **{N:Quand on monte / descend (3D)}** menjalankan apa pun yang kamu mau saat itu: pesan, suara, musik.'),
 ('img', 'monter/{langue}/monte.png', 'Pesan saat karakter naik ke mobil'),
 ('ul', [
  '**{N:Quand on monte / descend (3D)}**: pilih kendaraannya, lalu **{N:On monte}** atau **{N:On descend}**.',
  "**{N:Monter / descendre (3D)}**: membuat karakter naik atau turun. **{N:L'un ou l'autre}**: ia turun jika sedang di dalam, jika tidak ia naik.",
  '**{N:Si est dans un véhicule (3D)}**: dua keluaran, ya dan tidak. Contoh: penjaga tidak menyerang pemain yang ada di mobil.',
 ]),
 ('p', 'Dengan **{N:Monter (de loin)}**, karakter naik meskipun berada di ujung lain adegan. Contoh: sentuh mobil untuk naik.'),
 ('img', 'monter/{langue}/toucher.png', 'Cukup sentuh mobilnya untuk naik'),

 ('h2', 'Kalau tidak berhasil', 'souci'),
 ('ul', [
  '**Tidak ada tombol**: dekati lagi, dan pastikan kotaknya sudah dicentang.',
  '**Tetap tidak ada tombol**: karaktermu harus diatur ke **{N:Personnage (joystick, saut)}**, dan **{N:Commandes}**-nya jangan **{N:Aucune}**.',
  '**Mobil pergi tanpa aku**: kotak **{N:On peut monter dedans}** belum dicentang.',
  '**Motor yang terparkir masih ada pengendaranya**: motor itu dari versi lama. Hapus berkasnya di **{N:Assets}**, lalu tambahkan lagi.',
  '**Semua ini tidak ada di 2D**: kendaraan hanya ada di adegan 3D.',
 ]),

 ('h2', 'Langkah berikutnya', 'plus'),
 ('p', 'Di **{N:Exemples}**, buka “Naik ke kendaraan”: seorang ksatria, truk, dan motor terbang. Baca juga [Membuat mobil](guide:voiture) dan [Membuat motor terbang](guide:vaisseau).'),
]
