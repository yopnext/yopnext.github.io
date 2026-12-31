"""Guide « Le pantin physique » (YopNext), langue tr. Mise en forme : voir outils/generer_site.py."""
TITRE = "Fizikli kukla"
MENU = "Fizikli kukla"
SOUS_TITRE = "Rehber · ekran görüntüleriyle"
DESCRIPTION = "YopNext'te resimleri birbirine bağlayarak buggy, vinç, köprü veya bez bebek yapmak: tekerlekler, yaylar, halatlar, motorlar, parmakla deneme ve düğümler."
RETOUR = "← Yop2D"
DEPUIS = "ℹ️ YopNext için, 302 sürümünden itibaren."
PIED = "YopNext · Fizikli kukla"
BLOCS = [
 ('h2', "Ne işe yarar", 'but'),
 ('p', "Fizikli kukla, birbirine bağlı birkaç resimden oluşur. Gerçekten düşer, yuvarlanır ve sallanırlar. Buggy, vinç, köprü, bez bebek yapabilirsin... 2D sahneler içindir."),
 ('img', 'pantin_1.jpg', "Kukla aracı: solda parçalar, altta bağlar, sağda ayarlar"),
 ('tip', "Kendin canlandırdığın bir karakter (yürüme, el sallama) için **{N:Animé}** seçeneğini seç."),
 ('h2', "1. Parçaları ekle", 'pieces'),
 ('ol', [
  "**{N:Outils}** düğmesine, sonra **{N:Pantin...}** seçeneğine dokun. Sol üstte **{N:Physique}** seç.",
  "**{N:Ajouter des morceaux}** seçeneğine dokunup resimlerini seç ya da **{N:Importer...}** ile cihazından al. Her parça için bir resim gerekir: şasi, tekerlek, kafa...",
  "Parçaları sürükleyip birleştir. Birbirine değen iki parça biraz üst üste binmelidir.",
 ]),
 ('tip', "Tek bir resmin mi var? **{N:Découper un personnage}** onu parçalara böler."),
 ('h2', "2. Parçaları bağla", 'liaisons'),
 ('p', "**{N:Physique}** sekmesini aç. Alttan bir bağa, sonra iki parçanın üst üste bindiği yere dokun. Yay, halat ve makara için parmağını bir parçadan diğerine kaydır."),
 ('img', 'pantin/{langue}/liaisons.jpg', "“Tüm bağlar” örneği: her kutuda bir bağ"),
 ('table', ["Bağ", "Ne yapar", "Ne için"], [
  ["{N:Charnière}", "Parça bir nokta etrafında döner.", "Bir kol, bir kapı"],
  ["{N:Soudure}", "İki parça yapışık kalır. **{N:Souple}** ile biraz sallanırlar.", "Boynun üstünde bir kafa"],
  ["{N:Ressort}", "Uzar, kısalır ve geri gelir.", "Bir amortisör"],
  ["{N:Corde}", "Parçayı itmeden tutar.", "Yıkım topu, fener"],
  ["{N:Roue}", "Parça yuvarlanır; süspansiyonu ve motoru vardır.", "Bir araba"],
  ["{N:Glissière}", "Parça bir çizgi boyunca kayar.", "Asansör, piston"],
  ["{N:Poulie}", "Bir parça çıkarken diğeri iner.", "Karşı ağırlık"],
 ]),
 ('tip', "**{N:Deviner les liaisons}** üst üste binen parçaları kendiliğinden bağlar. Yuvarlak bir parça tekerlek olur."),
 ('h2', "3. Ayarla", 'regler'),
 ('p', "Bir bağın yuvarlağına veya bir parçaya dokun: ayarları sağda görünür."),
 ('ul', [
  "**{N:Moteur}**: tekerlek veya menteşe kendi kendine döner. Menteşe, vinç kolu gibi bir açıya da yönelebilir.",
  "**{N:Raideur}** ve **{N:Amortissement (%)}**: ne kadar sertse o kadar az ezilir; ne kadar sönümlüyse sekmesi o kadar çabuk durur.",
  "**{N:Peut casser}**: darbe çok güçlüyse bağ kopar.",
  "**{N:Fixe}**: parça artık kıpırdamaz, diğerleri onun etrafında hareket eder.",
  "**{N:Poids}**, **{N:Rebond (%)}** ve **{N:Frottement}** her parça için ayarlanır. Sürtünme artınca tekerlek yolu daha iyi tutar.",
  "**{N:Se prend au doigt}**: bu ayar hiçbir şey seçili değilken görünür. **{N:Oui}** olursa oyuncu oyun sırasında parçaları tutabilir, birkaçını aynı anda bile.",
 ]),
 ('img', 'pantin_2.jpg', "Ön tekerleğin motoru: hızı ve gücü"),
 ('h2', "4. Dene, sonra yerleştir", 'essayer'),
 ('ol', [
  "**{N:Essayer}** düğmesine dokun. Bir parçayı parmağınla tutup çek. **{N:Ralenti}** ne olduğunu iyi gösterir, **{N:Secouer}** her şeyin sağlam olup olmadığına bakar.",
  "**{N:Arrêter}** düğmesine dokun, gerekirse düzelt, sonra **{N:Enregistrer}** düğmesine dokun.",
  "**{N:Poser dans la scène}** düğmesine dokun. Bir zemin de gerekir: davranışı **{N:Solide (ne bouge pas)}** olan bir nesne.",
 ]),
 ('img', 'pantin_3.jpg', "Deneme sırasında buggy engebeli zeminde gider"),
 ('h2', "5. Düğümlerle yönet", 'noeuds'),
 ('p', "Onun için dört düğüm var. **{N:Physique}** ailesinde, **{N:Pantin physique}** başlığı altındalar. **{N:Pièce (vide : toutes)}** alanına bir parçanın adını yaz ya da hepsi için boş bırak."),
 ('img', 'pantin/{langue}/rouler.png', "Sağ düğmeye basıldığı sürece buggy ilerler"),
 ('ul', [
  "**{N:Moteur du pantin}**: saniyedeki tur sayısıyla hız. Eksi sayı geri götürür, 0 motoru kapatır. Menteşe bir açıya yöneliyorsa o açıyı yaz.",
  "**{N:Casser une liaison (pantin)}**: parça ayrılır.",
  "**{N:Changer une pièce (pantin)}**: bir parçayı göster, gizle, büyüt veya ağırlaştır.",
  "**{N:Régler une liaison (pantin)}**: sertliği, sönümü veya motorun gücünü değiştir.",
 ]),
 ('tip', "Araçta motor **{N:Oui}** olmalıdır, yoksa **{N:Moteur du pantin}** hiçbir şey yapmaz. Buggy'nin oyuncuyu beklemesi için hızını 0 yap."),
 ('h2', "Çalışmıyorsa", 'souci'),
 ('ul', [
  "**Bağ yerleşmiyor**: iki parçanın üst üste bindiği bir yere dokun.",
  "**Bir parça kendi kendine düşüyor**: onu tutan bağ yok.",
  "**Her şey boşluğa düşüyor**: zemin **{N:Solide (ne bouge pas)}** değil.",
  "**Araba ilerlemiyor**: **{N:Force du moteur}** değerini veya tekerleklerin sürtünmesini artır.",
  "**Eksik parça var**: fizikli kuklada en fazla 24 parça olur.",
 ]),
 ('h2', "Daha fazlası", 'plus'),
 ('p', "**{N:Exemples}** bölümünde her şeyi parmağınla tutmak için “Tüm bağlar” örneğini, eksiksiz bir oyun için “Buggy atölyesi” örneğini aç. İki sıradan nesneyi bağlamak için **{N:Relier}** düğümü de var."),
]
