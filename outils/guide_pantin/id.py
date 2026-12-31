"""Guide « Le pantin physique » (YopNext), langue id. Mise en forme : voir outils/generer_site.py."""
TITRE = "Boneka fisika"
MENU = "Boneka fisika"
SOUS_TITRE = "Panduan · dengan gambar"
DESCRIPTION = "Menyambung beberapa gambar di YopNext untuk membuat buggy, derek, jembatan, atau boneka kain: roda, pegas, tali, motor, mencoba dengan jari, dan node."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ Untuk YopNext, mulai versi 302."
PIED = "YopNext · Boneka fisika"
BLOCS = [
 ('h2', "Untuk apa ini", 'but'),
 ('p', "Boneka fisika terbuat dari beberapa gambar yang saling tersambung. Semuanya jatuh, menggelinding, dan berayun sungguhan. Kamu bisa membuat buggy, derek, jembatan, boneka kain... Ini untuk adegan 2D."),
 ('img', 'pantin_1.jpg', "Alat Boneka: bagian di kiri, sambungan di bawah, pengaturan di kanan"),
 ('tip', "Untuk karakter yang kamu animasikan sendiri (berjalan, melambai), pilih saja **{N:Animé}**."),
 ('h2', "1. Menambahkan bagian", 'pieces'),
 ('ol', [
  "Ketuk **{N:Outils}**, lalu **{N:Pantin...}** Di kiri atas, pilih **{N:Physique}**.",
  "Ketuk **{N:Ajouter des morceaux}** dan pilih gambarmu, atau ambil dari perangkatmu dengan **{N:Importer...}** Perlu satu gambar per bagian: rangka, roda, kepala...",
  "Seret bagian-bagiannya untuk merakit. Dua bagian yang bersentuhan harus sedikit bertumpuk.",
 ]),
 ('tip', "Hanya punya satu gambar? **{N:Découper un personnage}** memotongnya jadi beberapa bagian."),
 ('h2', "2. Menyambung bagian", 'liaisons'),
 ('p', "Buka tab **{N:Physique}**. Ketuk satu sambungan di bawah, lalu tempat dua bagian bertumpuk. Untuk pegas, tali, dan katrol, geser jari dari satu bagian ke bagian lain."),
 ('img', 'pantin/{langue}/liaisons.jpg', "Contoh “Semua sambungan”: satu sambungan per kotak"),
 ('table', ["Sambungan", "Fungsinya", "Untuk membuat"], [
  ["{N:Charnière}", "Bagian berputar mengelilingi satu titik.", "Lengan, pintu"],
  ["{N:Soudure}", "Kedua bagian tetap menempel. Dengan **{N:Souple}**, keduanya sedikit bergoyang.", "Kepala di atas leher"],
  ["{N:Ressort}", "Meregang, menyusut, lalu kembali.", "Peredam kejut"],
  ["{N:Corde}", "Menahan bagian tanpa mendorongnya.", "Bola penghancur, lentera"],
  ["{N:Roue}", "Bagian menggelinding, dengan suspensi dan motor.", "Mobil"],
  ["{N:Glissière}", "Bagian bergeser di sepanjang garis.", "Lift, piston"],
  ["{N:Poulie}", "Saat satu bagian naik, yang lain turun.", "Pemberat penyeimbang"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** menyambung sendiri bagian yang bertumpuk. Bagian yang bulat menjadi roda."),
 ('h2', "3. Mengatur", 'regler'),
 ('p', "Ketuk lingkaran sebuah sambungan, atau sebuah bagian: pengaturannya muncul di kanan."),
 ('ul', [
  "**{N:Moteur}**: roda atau engsel berputar sendiri. Engsel juga bisa menuju suatu sudut, seperti lengan derek.",
  "**{N:Raideur}** dan **{N:Amortissement (%)}**: makin kaku, makin sedikit tertekan; makin teredam, makin cepat berhenti memantul.",
  "**{N:Peut casser}**: sambungan lepas jika benturannya terlalu keras.",
  "**{N:Fixe}**: bagian itu tidak bergerak lagi, yang lain bergerak di sekitarnya.",
  "**{N:Poids}**, **{N:Rebond (%)}**, dan **{N:Frottement}** diatur untuk setiap bagian. Dengan gesekan lebih besar, roda lebih mencengkeram jalan.",
  "**{N:Se prend au doigt}**: pengaturan ini terlihat saat tidak ada yang dipilih. Pada **{N:Oui}**, pemain bisa memegang bagian-bagiannya selama permainan, bahkan beberapa sekaligus.",
 ]),
 ('img', 'pantin_2.jpg', "Motor roda depan: kecepatan dan tenaganya"),
 ('h2', "4. Mencoba, lalu menaruh", 'essayer'),
 ('ol', [
  "Ketuk **{N:Essayer}**. Pegang satu bagian dengan jari dan tarik. **{N:Ralenti}** menunjukkan dengan jelas apa yang terjadi, **{N:Secouer}** memeriksa apakah semuanya kuat.",
  "Ketuk **{N:Arrêter}**, perbaiki jika perlu, lalu ketuk **{N:Enregistrer}**.",
  "Ketuk **{N:Poser dans la scène}**. Perlu juga tanah: objek dengan perilaku **{N:Solide (ne bouge pas)}**.",
 ]),
 ('img', 'pantin_3.jpg', "Saat dicoba, buggy melaju di tanah bergelombang"),
 ('h2', "5. Mengendalikannya dengan node", 'noeuds'),
 ('p', "Ada empat node khusus untuknya. Kamu menemukannya di kelompok **{N:Physique}**, di bawah **{N:Pantin physique}**. Di **{N:Pièce (vide : toutes)}**, tulis nama satu bagian, atau biarkan kosong untuk semuanya."),
 ('img', 'pantin/{langue}/rouler.png', "Buggy maju selama tombol kanan ditekan"),
 ('ul', [
  "**{N:Moteur du pantin}**: kecepatan, dalam putaran per detik. Angka negatif membuatnya mundur, 0 mematikan motor. Jika engsel menuju suatu sudut, tulis sudut itu.",
  "**{N:Casser une liaison (pantin)}**: bagian itu terlepas.",
  "**{N:Changer une pièce (pantin)}**: menampilkan, menyembunyikan, memperbesar, atau memberatkan sebuah bagian.",
  "**{N:Régler une liaison (pantin)}**: mengubah kekakuan, peredaman, atau tenaga motor.",
 ]),
 ('tip', "Di alat itu, motor harus pada **{N:Oui}**, kalau tidak **{N:Moteur du pantin}** tidak melakukan apa pun. Setel kecepatannya ke 0 supaya buggy menunggu pemain."),
 ('h2', "Jika tidak berhasil", 'souci'),
 ('ul', [
  "**Sambungan tidak terpasang**: ketuk tempat dua bagian bertumpuk.",
  "**Satu bagian jatuh sendiri**: tidak ada sambungan yang menahannya.",
  "**Semuanya jatuh ke bawah**: tanahnya bukan **{N:Solide (ne bouge pas)}**.",
  "**Mobil tidak maju**: naikkan **{N:Force du moteur}**, atau gesekan rodanya.",
  "**Ada bagian yang kurang**: boneka fisika punya paling banyak 24 bagian.",
 ]),
 ('h2', "Lebih jauh", 'plus'),
 ('p', "Di **{N:Exemples}**, buka “Semua sambungan” untuk memegang semuanya dengan jari, dan “Bengkel buggy” untuk melihat gim lengkap. Untuk mengaitkan dua objek biasa, ada juga node **{N:Relier}**."),
]
