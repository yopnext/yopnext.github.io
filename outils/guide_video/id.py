"""Guide « video » (YopNext), langue : id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Memasang video di game dengan YopNext"
MENU = "Video"
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = "Intro, adegan film, atau layar TV: impor video ke YopNext, pasang di adegan, lalu kendalikan dengan node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 304. Tangkapan layar dalam bahasa Prancis."
PIED = "YopNext · Video"
BLOCS = [
 ('h2', "Gunanya apa", 'but'),
 ('p', "Intro sebelum menu, adegan film di antara dua level, TV di latar: kamu memasang video di adegan 2D seperti gambar, dan node mengendalikannya."),
 ('h2', "Mengimpor dan memasang video", 'importer'),
 ('ol', [
  "Ketuk **{N:Outils}** → **{N:Assets...}**, lalu folder **{N:Vidéos}**.",
  "Ketuk **{N:Importer...}** dan pilih berkasmu: MP4 atau WebM, paling besar 50 MB.",
  "Ketuk videonya, lalu **{N:Placer}**: video masuk ke adegan 2D yang terbuka. Perbesar dengan gagangnya.",
 ]),
 ('h2', "Pengaturan", 'regler'),
 ('img', 'video_1.jpg', "Di {N:Réglages}, bagian {N:Apparence}: pengaturan video"),
 ('ul', [
  "**{N:Vidéo}**: berkas yang diputar.",
  "**{N:Jouer au démarrage}**: {N:Oui} = mulai sendiri saat adegan dimulai. {N:Non} = menunggu node.",
  "**{N:En boucle}**: diulang tanpa henti. Cocok untuk TV atau latar bergerak.",
  "**{N:Volume (%)}**: 0 = tanpa suara.",
 ]),
 ('tip', "Di editor kamu melihat layar gelap dengan ▶: itu normal, video hanya diputar dalam game. Bentuknya tetap: kalau bentuk objeknya lain, muncul pita hitam."),
 ('h2', "Intro, lalu game", 'intro'),
 ('p', "Buat adegan yang hanya berisi video, cukup besar untuk memenuhi bingkai kuning. Biarkan **{N:Jouer au démarrage}** pada {N:Oui} dan **{N:En boucle}** pada {N:Non}. Di akhir, kita pindah adegan:"),
 ('img', 'video/{langue}/intro.png', "Setelah video selesai, game dimulai"),
 ('p', "Ingat mereka yang sudah menontonnya: tambahkan tombol kecil “Lewati”."),
 ('img', 'video/{langue}/passer.png', "Tombol untuk melewati intro"),
 ('img', 'video_2.jpg', "Dalam game: video memenuhi layar"),
 ('h2', "Mengendalikan video dengan node", 'noeuds'),
 ('img', 'video/{langue}/boutons.png', "Satu tombol untuk memutar, satu tombol untuk jeda"),
 ('ul', [
  "**{N:Jouer la vidéo}**: {N:Là où elle en était}, atau {N:Depuis le début}.",
  "**{N:Mettre la vidéo en pause}**: gambar tetap, suara berhenti.",
  "**{N:Arrêter la vidéo}**: jeda, lalu kembali ke awal.",
  "**{N:Quand la vidéo est finie}**: menjalankan lanjutannya. Video yang diulang tidak pernah selesai.",
 ]),
 ('h2', "Perlu diketahui", 'savoir'),
 ('ul', [
  "Video dipasang di adegan 2D. Untuk menampilkannya dalam game 3D, taruh di [HUD](guide:interface#hud).",
  "Berjalan di Android dan di game web. **Di PC (Windows) belum bisa diputar.**",
  "Empat video bisa diputar bersamaan, tidak lebih.",
  "Video menambah seluruh ukurannya ke game-mu. 1280 × 720 sudah lebih dari cukup.",
 ]),
 ('h2', "Kalau tidak berhasil", 'souci'),
 ('ul', [
  "**Layar tetap hitam**: perangkat tidak bisa membaca berkas itu. Ubah ke MP4 (H.264), 1280 × 720.",
  "**Berkas ditolak**: lebih dari 50 MB, atau bukan MP4 maupun WebM. Berkas .mov atau .avi harus diubah dulu.",
  "**Tidak ada suara di game web**: peramban menunggu pemain menyentuh layar untuk pertama kali.",
  "**Tidak terjadi apa-apa di akhir**: **{N:En boucle}** ada pada {N:Oui}.",
 ]),
 ('h2', "Lebih jauh", 'plus'),
 ('p', "Di **{N:Exemples}**, buka “Uji coba video”: empat tombol menunjukkan tiap node. Baca juga [Mode Novel](guide:novel) untuk bercerita di antara dua video."),
]
