TITRE = 'Membuat balapan 3D dengan lawan di YopNext'
MENU = 'Membuat balapan (3D)'
SOUS_TITRE = 'Panduan · dengan tangkapan layar'
DESCRIPTION = 'Sirkuit, lawan yang mengemudi sendiri, posisi, putaran, dan garis finis: balapan 3D lengkap di YopNext, hanya dengan beberapa node.'
DEPUIS = 'ℹ️ Untuk YopNext, mulai versi 318. Tangkapan layar dalam bahasa Prancis.'
PIED = 'YopNext · Membuat balapan (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Kamu butuh kendaraan: [mobil](guide:voiture) atau [motor terbang](guide:vaisseau). Panduan ini menambahkan balapannya.'),
 ('img', 'course_1.jpg', 'Posisi, putaran, peta mini, dan spidometer di “Motor Gurun”'),

 ('h2', '1. Sirkuit', 'circuit'),
 ('ol', [
  'Letakkan objek kecil, misalnya **{N:Plaque}**, di tengah lintasan: satu kira-kira setiap 15 meter, dan satu lagi di tikungan.',
  'Beri semuanya tag yang sama, misalnya `track`.',
  'Hapus centang **{N:Visible}**: pemain tidak akan melihatnya, tetapi sirkuit tetap berfungsi.',
 ]),
 ('att', 'Letakkan **sesuai urutan balapan**: yang dihitung adalah urutan di daftar **{N:Objets de la scène}**. Yang pertama adalah garis start, dan perlu paling sedikit 3.'),

 ('h2', '2. Lawan', 'adversaires'),
 ('p', 'Tambahkan satu mobil atau motor lagi, lalu dua node ini:'),
 ('img', 'course/{langue}/rivale.png', 'Lawan mengelilingi sirkuit, terus-menerus'),
 ('ul', [
  'Ia **benar-benar mengemudi**: mengerem sebelum tikungan, mengikuti gundukan, dan kembali ke lintasan kalau tersangkut.',
  '**{N:Vitesse}** dalam meter per detik: 22 = sekitar 80 km/j. Terlalu kuat untuk pemain? Kecilkan angka ini.',
  'Beberapa lawan: satu node **{N:Suivre le parcours}** untuk masing-masing, dengan kecepatan sedikit berbeda.',
 ]),

 ('h2', '3. Posisi dan putaran', 'place'),
 ('p', 'Node hijau **{N:Course (3D)}** tahu segalanya tentang balapan. Di sini, variabel `position` mengikuti posisi pemain. Tampilkan dengan teks: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'Posisi pemain, 5 kali per detik'),
 ('ul', [
  '**{N:Sa place}**: 1 = pemain di posisi pertama.',
  '**{N:Son tour}**: putaran saat ini, 1 saat start.',
  '**{N:Ses tours finis}**: 0 saat start.',
  '**{N:Combien de concurrents}**: pemain ikut dihitung.',
  '**{N:Distance à la piste (m)}**: untuk tahu apakah pemain keluar lintasan.',
 ]),
 ('tip', 'Memotong jalan tidak ada gunanya: semua titik harus dilewati. Di adegan HUD-mu, tambahkan juga **{N:Mini-carte}** dan **{N:Compteur de vitesse}**.'),

 ('h2', '4. Garis finis', 'arrivee'),
 ('p', 'Peristiwa **{N:Quand un tour est fini}** berjalan setiap kali garis dilewati. Setelah 3 putaran, balapan selesai:'),
 ('img', 'course/{langue}/arrivee.png', 'Setelah 3 putaran: muncul pesan, dan motor berhenti'),
 ('p', 'Untuk tahu apakah pemain menang, lihat **{N:Sa place}** pada saat itu.'),

 ('h2', '5. Pemain keluar lintasan', 'piste'),
 ('p', 'Setiap detik, kita periksa apakah ia jauh. Lebih dari 20 meter, ia dikembalikan ke sirkuit:'),
 ('img', 'course/{langue}/piste.png', 'Tersesat di gurun? Kembali ke lintasan'),

 ('h2', 'Kalau tidak berhasil', 'souci'),
 ('ul', [
  '**Posisi tetap 0**: perlu paling sedikit satu lawan dengan **{N:Suivre le parcours}**, diatur ke **{N:Course (en boucle)}** atau **{N:Course avec dépassements (en boucle)}**.',
  '**Lawan pergi ke mana-mana**: titik-titiknya tidak berurutan. Lihat daftar **{N:Objets de la scène}**.',
  '**Lawan memotong tikungan**: tambahkan satu titik di tengah tikungan.',
 ]),

 ('h2', 'Langkah berikutnya', 'plus'),
 ('p', 'Di **{N:Exemples}**, buka “Motor Gurun”: 3 putaran melawan 3 lawan, hitung mundur, turbo, dan tombol sendiri. Semuanya dibuat dengan node. Baca juga [Kamera adegan 3D](guide:camera-3d) dan [Mesin, debu, dan jejak ban](guide:objet#moteur).'),
]
