TITRE = 'Membuat motor terbang yang bisa dikemudikan di YopNext'
MENU = 'Membuat motor terbang (3D)'
SOUS_TITRE = 'Panduan · dengan tangkapan layar'
DESCRIPTION = 'Motor terbang atau pesawat 3D yang melayang di atas tanah, mengikuti lereng, dan miring saat menikung di YopNext: kendali, pengaturan, turbo, dan node.'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 318. Tangkapan layar dalam bahasa Prancis.'
PIED = 'YopNext · Membuat motor terbang (3D)'
RETOUR = '← Yop2D'
BLOCS = [

 ('h2', 'Motor siap pakai', 'prete'),
 ('ol', [
  'Di adegan 3D, sentuh **{N:+ Ajouter...}**, lalu **{N:Moto volante}**.',
  'Sentuh **{N:▶  Jouer}**. Motor melayang **tanpa satu node pun**, dan kamera mengikutinya.',
 ]),
 ('img', 'vaisseau_1.jpg', 'Game “Motor Gurun”, bisa dibuka di {N:Exemples}'),

 ('h2', 'Mengemudi', 'conduire'),
 ('ul', [
  '**{N:Accélérer}**: motor maju. **{N:Freiner}**: motor melambat, tetapi tidak pernah mundur.',
  '**{N:Reculer}**: tombol terpisah, untuk membebaskan diri.',
  '**<** dan **>**: motor berbelok dan miring. Kalau jarimu tergelincir dari tombol, motor terus berbelok sampai jarimu diangkat.',
  'Di PC: tombol panah keyboard.',
 ]),
 ('p', 'Motor mengikuti lereng sendiri dan tidak pernah terbalik. Tebing yang terlalu curam menghentikannya.'),

 ('h2', 'Pengaturan', 'reglages'),
 ('p', 'Pilih motornya. Di **{N:Réglages}**, bagian **{N:Comportement}**, sentuh **{N:Réglages...}**.'),
 ('img', 'vaisseau_2.jpg', 'Cara bergerak {N:Vaisseau} dan pengaturannya'),
 ('ul', [
  '**{N:Hauteur de vol (m)}**: jarak antara tanah dan motor.',
  '**{N:Penche (°)}**: seberapa miring saat menikung. 0 = tetap datar.',
  '**{N:Vitesse (km/h)}**, **{N:Accélération}**, dan **{N:Freins}**: makin besar angkanya, makin cepat motor melaju, berakselerasi, atau berhenti.',
  '**{N:Adhérence (%)}**: makin kecil angkanya, makin tergelincir ke samping saat menikung.',
 ]),
 ('tip', '**{N:Commandes}** sama seperti untuk mobil: tombol, joystick, atau memiringkan perangkat. Baca [Membuat mobil](guide:voiture#reglages).'),

 ('h2', 'Dengan model 3D-mu sendiri', 'modele'),
 ('p', 'Impor modelmu dan letakkan di adegan. Di **{N:Réglages}**, bagian **{N:Comportement}**, pilih **{N:Vaisseau}**. Cocok untuk motor, pesawat luar angkasa, permadani terbang...'),

 ('h2', 'Turbo', 'turbo'),
 ('p', 'Letakkan objek di lintasan, misalnya panah, dan beri tag `turbo`. Lalu tambahkan dua node ini:'),
 ('img', 'vaisseau/{langue}/turbo.png', 'Motor menyentuh panah: tambah 45 km/j selama 1,3 detik'),
 ('p', 'Node **{N:Turbo (véhicule 3D)}** juga berfungsi untuk mobil. Mengerem menghentikan efeknya.'),

 ('h2', 'Mengendalikan motor dengan node', 'commander'),
 ('p', 'Node **{N:Commander le véhicule (3D)}** mengemudi menggantikan pemain. Contoh: motor menunggu 3 detik sebelum berangkat.'),
 ('img', 'vaisseau/{langue}/depart.png', 'Start dari posisi diam, seperti balapan sungguhan'),
 ('ul', [
  "**{N:L'arrêter}**: motor mengerem dan tidak merespons lagi. **{N:Laisser conduire}**: pemain memegang kendali lagi.",
  '**{N:Accélérer}**, **{N:Freiner}**, **{N:Reculer}**: untuk adegan film atau pengemudi buatanmu.',
  '**{N:Tourner à gauche}**, **{N:Tourner à droite}**, **{N:Aller tout droit}**: hanya arahnya.',
  '**{N:Remettre sur la piste}**: motor dikembalikan ke tengah sirkuit, diam, menghadap arah yang benar.',
 ]),
 ('att', 'Perintah berlaku sampai **{N:Laisser conduire}**. Kalau pemain tidak bisa mengemudi lagi, node inilah yang kurang.'),
 ('p', 'Karaktermu juga bisa naik dan turun dari motor (versi 319): baca [Naik ke kendaraan](guide:monter).'),

 ('h2', 'Kalau tidak berhasil', 'souci'),
 ('ul', [
  '**{N:Vaisseau} tidak ada di daftar**: hanya ada di adegan 3D.',
  '**Motor mundur saat digas**: bagian depan modelmu ada di sisi yang salah. Putar modelnya di program 3D, atau pakai yang lain.',
  '**Motor menembus dinding**: atur dindingnya ke **{N:Solide (ne bouge pas)}**.',
  '**Turbo tidak berpengaruh**: tag objek dan tag di node harus ditulis sama persis.',
 ]),

 ('h2', 'Langkah berikutnya', 'plus'),
 ('p', 'Tambahkan lawan: [Membuat balapan](guide:course). Gambar tombolmu sendiri dan tempelkan di tepi layar: [Tombol dan antarmuka](guide:interface#hud). Gambar gurunnya: [Medan 3D](guide:terrain).'),
]
