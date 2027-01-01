TITRE = 'Musuh yang memutari dinding di YopNext'
MENU = 'Musuh yang memutari dinding (2D)'
SOUS_TITRE = 'Panduan · dengan tangkapan layar'
DESCRIPTION = 'Di YopNext, musuh menemukan sendiri jalan ke pahlawan: ia memutari dinding dan lewat pintu yang terbuka. Dengan satu node saja, atau tanpa node dengan patroli.'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 320. Tangkapan layar dalam bahasa Prancis.'
PIED = 'YopNext · Musuh yang memutari dinding (2D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Di penjara bawah tanah atau labirin yang dilihat dari atas, musuh mencari jalannya sendiri. Tidak ada petak atau titik yang perlu ditaruh: ia melihat dindingmu.'),
 ('img', 'contourner_1.jpg', 'Yang merah memutari dinding untuk mencapai pahlawan biru. Yang abu-abu berjalan lurus: ia tersangkut'),

 ('h2', 'Dengan node', 'noeud'),
 ('ol', [
  'Taruh pahlawanmu dan atur ke **{N:Personnage vu de dessus}**. Atur dindingmu ke **{N:Solide (ne bouge pas)}**.',
  'Taruh musuh dan atur juga ke **{N:Personnage vu de dessus}**, dengan **{N:Commandes}** di **{N:Aucune}**.',
  'Di bagian node, sambungkan **{N:Au démarrage}** ke **{N:Poursuivre}**: musuh dulu, lalu pahlawan.',
  'Ketuk **{N:▶  Jouer}** dan bersembunyilah di balik dinding: ia akan memutarinya.',
 ]),
 ('img', 'contourner/{langue}/poursuivre.png', 'Dua node sudah cukup'),
 ('ul', [
  '**{N:Contourne les murs}** atau **{N:Va tout droit}**: node baru langsung memutar. Di proyek lamamu tidak ada yang berubah: ia berjalan lurus sampai kamu memilih yang lain.',
  "**{N:Sans passage : s'approche}**: jika semuanya tertutup, ia mendekati pahlawan sedekat mungkin.",
  '**{N:Sans passage : attend}**: jika semuanya tertutup, ia berhenti. Ia berjalan lagi begitu ada jalan terbuka.',
 ]),

 ('h2', 'Penjaga yang berpatroli, tanpa node', 'patrouille'),
 ('ol', [
  'Atur penjaga ke **{N:Patrouille}**, lalu ketuk **{N:Réglages...}**.',
  'Atur **{N:Départ vers}** ke **{N:Haut}** atau **{N:Bas}**: dengan begitu ia bisa bergerak ke segala arah.',
  'Tulis jarak di **{N:Poursuit le héros (m)}**, misalnya `5`.',
  "Dua pengaturan muncul: **{N:Devant un mur}** (pilih **{N:Contourne}**) dan **{N:Sans passage}** ({N:S'approche} atau {N:Attend}).",
 ]),
 ('img', 'contourner_2.jpg', 'Patroli dan dua pengaturannya: {N:Devant un mur} dan {N:Sans passage}'),
 ('p', 'Jika pahlawan terlalu jauh, penjaga kembali ke tempatnya sambil memutari dinding, lalu berpatroli lagi.'),

 ('h2', 'Apa yang dianggap dinding', 'murs'),
 ('ul', [
  'Objek yang diatur ke **{N:Solide (ne bouge pas)}**, latar padat yang dilukis dengan kuas, dan [zona dengan banyak titik](guide:zone-points) yang menghalangi.',
  'Bukan dinding: **{N:Décor (traversable)}**, dan objek yang **{N:Capteur (détecte, sans choc)}**-nya dicentang.',
  'Peti yang diatur ke **{N:Tombe (gravité)}** juga bukan dinding: musuh mendorongnya.',
  'Musuh memperhitungkan ukurannya: monster besar tidak muat lewat celah kecil.',
 ]),
 ('tip', 'Pintu yang terbuka atau tertutup selama permainan mengubah jalannya: ia mencari jalan lain sendiri.'),

 ('h2', 'Jika tidak berhasil', 'souci'),
 ('ul', [
  '**Ia tersangkut di dinding**: pastikan node diatur ke **{N:Contourne les murs}**.',
  '**Ia tidak bergerak**: mungkin jalannya terlalu sempit untuknya. Kecilkan musuh atau lebarkan lorongnya.',
  '**Ia menembus dinding**: dindingmu diatur ke **{N:Décor (traversable)}**. Atur ke **{N:Solide (ne bouge pas)}**.',
  '**Aku tidak melihat {N:Devant un mur}**: **{N:Départ vers}** harus di **{N:Haut}** atau **{N:Bas}**, dan harus ada jarak di **{N:Poursuit le héros (m)}**.',
  '**Gimku dilihat dari samping, atau 3D**: di sana musuh selalu berjalan lurus.',
  '**Musuh-musuhku saling bertumpuk**: mereka memutari dinding, tetapi tidak saling menghindar.',
 ]),

 ('h2', 'Langkah berikutnya', 'plus'),
 ('p', 'Di **{N:Exemples}**, buka “Penjaga ruang bawah tanah” dan tutup pintunya untuk melihat mereka berganti jalan. Baca juga [Perilaku](guide:comportement#patrouille) dan [Melukis dekor](guide:pinceau-2d).'),
]
