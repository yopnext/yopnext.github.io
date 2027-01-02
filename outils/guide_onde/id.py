TITRE = 'Gelombang kejut di YopNext'
MENU = 'Gelombang kejut'
SOUS_TITRE = 'Panduan · dengan tangkapan layar'
DESCRIPTION = 'Di YopNext, satu node saja melepaskan gelombang kejut yang membengkokkan gambar, di 2D dan 3D: ledakan, mesin kapal, pukulan sangat kuat. Dengan contoh kapal dan asap hitamnya.'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 321.'
PIED = 'YopNext · Gelombang kejut'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Sebuah cincin keluar dari objek, membesar dan membengkokkan gambar di belakangnya, seolah udara terpuntir. Cocok untuk ledakan, mesin kapal atau pukulan yang sangat kuat. Cukup satu node, sama untuk 2D dan 3D.'),
 ('img', 'onde_1.jpg', 'Gelombang membengkokkan langit di sekitar kapal'),

 ('h2', 'Melepaskan gelombang', 'noeud'),
 ('ol', [
  'Di node, tambahkan sebuah peristiwa, misalnya **{N:Au clic sur un objet}**.',
  'Hubungkan ke **{N:Onde de choc}** (di **{N:Particules et effets}**) dan pilih objek asalnya.',
  'Sentuh **{N:▶  Jouer}**, lalu sentuh objeknya: gelombang keluar.',
 ]),
 ('img', 'onde/{langue}/onde.png', 'Menyentuh kapal melepaskan gelombang kuat'),
 ('tip', 'Tidak ada yang perlu ditaruh di adegan: gelombang keluar dari tengah objek. Ia tetap di tempat ia muncul, walaupun objeknya terus berjalan.'),

 ('h2', 'Pengaturannya', 'reglages'),
 ('ul', [
  '**Kekuatan**: {N:Légère}, {N:Normale}, {N:Forte} atau {N:Énorme}.',
  '**{N:Taille (m)}**: sejauh mana cincin menyebar di sekitar objek.',
  '**{N:Secondes}**: lamanya. Singkat berarti hentakan keras; lama berarti gelombang lambat.',
  '**{N:Bords simples}** atau **{N:Bords colorés}**: dengan warna, tepinya sedikit berkilau seperti pelangi.',
 ]),

 ('h2', 'Kapal dan asap hitamnya', 'vaisseau'),
 ('p', 'Asap tidak ada di node ini: itu efek dari alat [Partikel](guide:particules), yang menempel pada kapal.'),
 ('ol', [
  'Sentuh **{N:Outils}**, lalu **{N:Particules...}**, dan pilih model **{N:Fumée}**.',
  'Di halaman **{N:Apparence}**, pakai warna hampir hitam dan naikkan **{N:Opacité}**.',
  'Di halaman **{N:Mouvement}**, arahkan **{N:Direction}** ke bagian belakang kapal. Di 3D, geser **{N:Avant / arrière}** penuh ke belakang.',
  'Sentuh **{N:Enregistrer}**, lalu **{N:Poser dans la scène}**, dan letakkan asap di belakang kapal.',
  'Sentuh asapnya dan, di pengaturannya, pilih kapal di **{N:Parent}**: asap mengikutinya ke mana pun ([selengkapnya](guide:parents)).',
  'Untuk gelombang teratur, hubungkan **{N:Toutes les}** ke **{N:Onde de choc}**, dengan kapal.',
 ]),
 ('img', 'onde_2.jpg', 'Efek yang sama di 3D: tiang-tiang membengkok saat gelombang lewat'),

 ('h2', 'Jika tidak berhasil', 'souci'),
 ('ul', [
  '**Hampir tidak terlihat**: gelombang membengkokkan apa yang ada di belakangnya. Di latar polos, tidak ada yang bisa dibengkokkan. Tambahkan dekor: bintang, pohon, dinding.',
  '**Tidak ada gelombang di 3D**: ia mati saat **{N:Qualité 3D}** ada di **{N:Basse}**, atau saat **{N:Automatique}** menurunkan kualitas karena perangkat kewalahan. Pengaturan ini ada di [pengaturan adegan](guide:scene).',
  '**Tombolku ikut membengkok**: di 2D, gelombang membengkokkan seluruh gambar, termasuk tombol. Di 3D, tombol HUD tidak bergerak.',
  '**Sebuah gelombang tiba-tiba hilang**: paling banyak ada 6 sekaligus. Yang tertua memberi tempat.',
 ]),

 ('h2', 'Langkah berikutnya', 'plus'),
 ('p', 'Di **{N:Exemples}**, buka “Kapal gelap”: di sana ada gelombang dan asapnya, di 2D lalu di 3D.'),
]
