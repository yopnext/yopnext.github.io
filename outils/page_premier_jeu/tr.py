"""Page pour débutants « Créer un jeu Android sans programmer », langue : tr (traduite par Claude, PAS RELUE). Mise en forme : voir outils/generer_site.py."""
TITRE = "Kodlama bilmeden Android oyunu yapmak: adım adım ilk oyunun"
MENU = "İlk Android oyununu yap"
SOUS_TITRE = "Yeni başlayanlar için ders · önceden bir şey bilmek gerekmez · ücretsiz"
DESCRIPTION = "Kod yazmadan, doğrudan tabletinde veya telefonunda gerçek bir küçük Android oyunu yap: koşan ve zıplayan bir kahraman, paralar, skor ve sonunda kendi APK'n."
DEPUIS = "**YopNext** kullanıyoruz: Android'e (sürüm 8 ve üstü) veya Windows bilgisayara kurulan ücretsiz bir oyun motoru. [YopNext'i indir](accueil:essai)"
PIED = "YopNext · İlk oyununu yap"
BLOCS = [
 ("img", "premier_jeu/{langue}/0.jpg", "Yapacağın oyun: bir cüce koşar, zıplar ve 3 para toplar"),
 ("p", "Evet, **programlama bilmeden**, hatta **bilgisayar olmadan** Android oyunu yapılabilir. YopNext'te bir sahneye nesneler koyarsın, sonra ne olacağını söylemek için küçük kartları, yani **düğümleri** bağlarsın: \"cüce bir paraya değince para kaybolur\"."),
 ("p", "Bu sayfanın sonunda, telefonuna kurabileceğin ve arkadaşlarına verebileceğin eksiksiz küçük bir oyunun olacak."),

 ("h2", "1. Projeyi oluştur", "projet"),
 ("ol", [
  "YopNext'i [indirme düğmesiyle](accueil:essai) kur, sonra aç.",
  "**{N:+ Créer un projet...}** düğmesine dokun ve oyununun adını yaz.",
  "**2D** ve **{N:Paysage (couché)}** seçili kalsın, sonra **{N:Créer}** düğmesine dokun.",
 ]),
 ("img", "premier_jeu/{langue}/1.jpg", "Yeni bir 2D proje"),
 ("p", "**Sarı çerçeve** oyuncunun ne göreceğini gösterir. Çalışman kendiliğinden kaydedilir."),

 ("h2", "2. Zemini koy", "sol"),
 ("ol", [
  "Önce **{N:+ Ajouter...}**, sonra **{N:Formes de base}**, **{N:Carré}** ve **{N:Ajouter}** düğmelerine dokun.",
  "Sağda, **{N:Réglages}** içinde, **{N:Largeur, hauteur}** yanındaki küçük **zincire** dokunup onu kapat: genişlik ve yükseklik artık ayrı ayrı ayarlanır.",
  "Şu sayıları yaz: X = `0`, Y = `-4`, genişlik = `16`, yükseklik = `1`.",
  "**{N:Réglages}** içinde biraz aşağı in, **{N:Couleur}** düğmesine dokun ve bir yeşil seç.",
 ]),
 ("img", "premier_jeu/{langue}/2.jpg", "Zemin, sarı çerçevenin altını doldurur"),
 ("tip", "Bir kare zaten **{N:Solide (ne bouge pas)}** olarak ayarlıdır: kahraman üstünde yürüyebilir. Uzaklıklar metredir ve 0, 0 noktası çerçevenin ortasındadır."),

 ("h2", "3. Kahramanı ekle", "heros"),
 ("ol", [
  "Önce **{N:+ Ajouter...}**, sonra **{N:Formes de base}**, **{N:Image}** ve **{N:Ajouter}** düğmelerine dokun. Altta bir şerit açılır.",
  "Şeridin menüsünden **{N:Images fournies}** seç, **{N:Lutin}** resmine dokun, sonra şeridi çarpıyla kapat.",
  "Yerini yaz: X = `-5`, Y = `-2.9`.",
  "**{N:Réglages}** içinde **{N:Comportement}** bölümüne kadar in. **{N:Tombe (gravité)}** yazısına dokun ve **{N:Personnage de plateforme}** seç.",
 ]),
 ("img", "premier_jeu/{langue}/3.jpg", "Tek bir seçim, ve cüce koşup zıplayabilir"),
 ("p", "Sağ üstteki **{N:▶  Jouer}** düğmesine dokun. **<**, **>** ve **{N:Saut}** düğmeleri hazır: cücen koşuyor ve zıplıyor! Geri dönmek için **{N:Arrêter}** düğmesine dokun."),
 ("tip", "Kendi çizimlerin mi var? Aynı menüden **{N:Mes images}** seç."),

 ("h2", "4. Üç para ekle", "pieces"),
 ("ol", [
  "Cüceyi eklediğin gibi bir **{N:Pièce}** ekle.",
  "**{N:Réglages}** penceresinin en üstündeki **{N:Tag}** kutusuna `coin` yaz. Etiket, oyuna bu nesnenin bir para olduğunu söyler.",
  "Genişliğini `1` yap, sonra yerini yaz: X = `-1`, Y = `-2`.",
  "**{N:Dupliquer}** düğmesine dokun: kopyada aynı etiket zaten var. Yeri: X = `2`, Y = `-1.5`. Bunu almak için zıplamak gerekecek.",
  "Bir kez daha **{N:Dupliquer}** düğmesine dokun: X = `5`, Y = `-2`.",
 ]),
 ("img", "premier_jeu/{langue}/4.jpg", "Üç paranın etiketi aynı: coin (üçüncüsü sağdaki pencerenin arkasında)"),

 ("h2", "5. Skoru göster", "score"),
 ("p", "Skor, oyunun aklında tutması gereken bir sayıdır. Onu bir **değişkende** saklarız: adı olan bir kutu."),
 ("ol", [
  "Solda **{N:Variables...}**, sonra **{N:+ Variable}** düğmesine dokun.",
  "Ad olarak `score` yaz, başka bir şey değiştirme ve **{N:Valider}** düğmesine dokun. Pencereyi kapat.",
  "Önce **{N:+ Ajouter...}**, sonra **{N:Textes}**, **{N:Texte}** ve **{N:Ajouter}** düğmelerine dokun. Yukarı koy: X = `0`, Y = `3.5`.",
  "**{N:Le texte}** kutusuna `Skor: {score}` yaz.",
 ]),
 ("tip", "Oyun sırasında `{score}` yerine kendiliğinden sayı gelir. Süslü parantezleri { } unutma."),

 ("h2", "6. Paraları 3 düğümle topla", "noeuds"),
 ("p", "Başkaları burada kod yazardı. Sen yalnızca üç kart bağlıyorsun. Yukarıdaki **{N:Nœuds}** düğmesine dokun."),
 ("img", "premier_jeu/{langue}/5.jpg", "\"Cüce bir paraya değince parayı yok et, sonra skora 1 ekle\""),
 ("ol", [
  "Büyük **+** düğmesine, sonra **{N:Événements}** içinde **{N:Quand touche un tag}** düğmesine dokun. Kartta **{N:Lutin}** seç; **{N:Tag}** kutusuna, sonra listede **coin** yazısına dokun ve çarpıyla kapat.",
  "Parmağını kartın sağındaki küçük oka koy, teli sağa doğru çek ve boş bir yerde bırak. Menü açılır: **{N:Objets}**, sonra **{N:Détruire}** seç. İki kart zaten bağlandı!",
  "**{N:Détruire}** kartında **{N:L'objet concerné}** seç: bu, az önce değilen paradır.",
  "**{N:Détruire}** kartından bir tel çek: **{N:Variables}**, sonra **{N:Ajouter à variable}**. Bu kart **score** değerine zaten 1 ekler.",
 ]),
 ("p", "**{N:▶  Jouer}** düğmesine dokun: paralar kaybolur ve skor artar."),

 ("h2", "7. \"Kazandın!\" yazısını göster", "gagne"),
 ("ol", [
  "**{N:Ajouter à variable}** kartından bir tel çek: **{N:Conditions}**, sonra **{N:Si variable}**.",
  "**score** ve **{N:est au moins}** kalsın, `0` yerine `3` yaz.",
  "**{N:oui}** çıkışından bir tel çek: **{N:Affichage et sons}**, sonra **{N:Afficher}**. Kutuya `Kazandın!` yaz.",
 ]),
 ("img", "premier_jeu/{langue}/6.jpg", "Skor en az 3 ise \"Kazandın!\" göster"),

 ("h2", "8. Mavi bir gökyüzü", "ciel"),
 ("p", "**{N:Scène}** sekmesine dön, **{N:Réglages de la scène...}** düğmesine, **{N:Ambiance}** sekmesine ve **{N:Fond pendant le jeu}** yanındaki **{N:Changer}** düğmesine dokun. Bir mavi seç."),
 ("img", "premier_jeu/{langue}/8.jpg", "Üç para: kazandın!"),

 ("h2", "9. Oyununun APK'sını oluştur", "apk"),
 ("p", "**APK**, Android'e oyun kuran dosyadır. YopNext onu bilgisayar olmadan, doğrudan tabletinde veya telefonunda yapar."),
 ("ol", [
  "**{N:Projet}**, sonra **{N:Publier le jeu (APK, page web)...}** düğmesine dokun.",
  "Oyunun adını kontrol et ve **{N:Exporter le jeu en APK (Android)}** düğmesine dokun. Dosyanın nereye kaydedileceğini seç.",
  "Oyununu kurmak için dosyayı aç. Android izin ister: Play Store'dan gelmeyen bir oyun için bu normaldir.",
 ]),
 ("img", "premier_jeu/{langue}/7.jpg", "Android için bir APK ya da her yerde açılan bir web sayfası"),
 ("tip", "Bilgisayarda mı çalışıyorsun? APK bir Android cihazda yapılır: [projeni birinden ötekine geçir](guide:pc#passer). Bilgisayar bir Windows oyunu (.exe) veya bir web sayfası yapabilir."),

 ("h2", "Sık sorulan sorular", "questions"),
 ("ul", [
  "**Gerçekten ücretsiz mi?** Evet, YopNext ücretsiz indirilir ve reklam içermez.",
  "**Bilgisayar gerekli mi?** Hayır. Bu dersin tamamı tablette veya telefonda, parmakla yapılır.",
  "**3D oyun yapılabilir mi?** Evet, aynı düğümlerle: başta 2D yerine **3D** seç.",
  "**Oyunumu bir arkadaşıma nasıl veririm?** Ona APK dosyasını gönder: oynamak için YopNext gerekmez.",
  "**Oyunu Google Play'de yayımlayabilir miyim?** Doğrudan değil: Google Play başka bir biçim, AAB ister ve YopNext bunu henüz yapmıyor. APK'yı veya web sayfasını paylaşabilirsin.",
 ]),

 ("h2", "Peki şimdi?", "suite"),
 ("ul", [
  "Bir düşman, canlar, ikinci bir bölüm veya müzik ekle: her fikrin mini kartı [Düğümlerle temel bilgiler](guide:bases) sayfasında.",
  "Parmağınla gerçek bir dekor boya: [Dekor boyamak (2D)](guide:pinceau-2d).",
  "Cücenin hızını ve zıplamasını ayarla: [Bir nesnenin davranışı](guide:comportement).",
  "Hazır bir oyunu aç ve nasıl çalıştığına bak: [giriş ekranında](guide:accueil) **{N:Exemples}** sekmesi.",
 ]),
]
