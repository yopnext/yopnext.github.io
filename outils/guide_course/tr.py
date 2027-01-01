TITRE = "YopNext'te rakipli 3D yarış yapmak"
MENU = 'Yarış yapmak (3D)'
SOUS_TITRE = 'Rehber · ekran görüntüleriyle'
DESCRIPTION = "Bir pist, kendi kendine süren rakipler, sıralama, turlar ve bitiş: YopNext'te birkaç düğümle eksiksiz bir 3D yarış."
DEPUIS = 'ℹ️ YopNext için, 318 numaralı sürümden itibaren. Ekran görüntüleri Fransızcadır.'
PIED = 'YopNext · Yarış yapmak (3D)'
RETOUR = '← Yop2D'
BLOCS = [
 ('p', 'Sürecek bir araca ihtiyacın var: [bir araba](guide:voiture) ya da [bir uçan motor](guide:vaisseau). Bu yardım yarışı ekler.'),
 ('img', 'course_1.jpg', '“Çöl Motorları”nda sıra, tur, mini harita ve hız göstergesi'),

 ('h2', '1. Pist', 'circuit'),
 ('ol', [
  'Pistin ortasına küçük nesneler koy, örneğin **{N:Plaque}**: yaklaşık her 15 metrede bir, virajlarda bir tane daha.',
  'Hepsine aynı etiketi ver, örneğin `track`.',
  '**{N:Visible}** işaretini kaldır: oyuncu onları görmez ama pist yine çalışır.',
 ]),
 ('att', 'Onları **yarış sırasına göre** koy: önemli olan **{N:Objets de la scène}** listesindeki sıradır. İlki başlangıç çizgisidir ve en az 3 tane gerekir.'),

 ('h2', '2. Rakipler', 'adversaires'),
 ('p', 'Bir araba ya da motor daha ekle, sonra şu iki düğümü:'),
 ('img', 'course/{langue}/rivale.png', 'Rakip pistte tur üstüne tur atar'),
 ('ul', [
  '**Gerçekten sürer**: virajlardan önce fren yapar, tümsekleri izler ve sıkışırsa piste döner.',
  '**{N:Vitesse}** saniyede metredir: 22 = yaklaşık 80 km/s. Oyuncu için çok mu güçlü? Bu sayıyı küçült.',
  'Birden çok rakip: her biri için, biraz farklı hızda bir **{N:Suivre le parcours}** düğümü.',
 ]),

 ('h2', '3. Sıra ve tur', 'place'),
 ('p', 'Yeşil **{N:Course (3D)}** düğümü yarış hakkında her şeyi bilir. Burada `position` değişkeni oyuncunun sırasını izler. Onu bir metinle göster: `{position}`.'),
 ('img', 'course/{langue}/place.png', 'Oyuncunun sırası, saniyede 5 kez'),
 ('ul', [
  '**{N:Sa place}**: 1 = birinci.',
  '**{N:Son tour}**: şu anki tur, başlangıçta 1.',
  '**{N:Ses tours finis}**: başlangıçta 0.',
  '**{N:Combien de concurrents}**: oyuncu da sayılır.',
  '**{N:Distance à la piste (m)}**: pistten çıkıp çıkmadığını bilmek için.',
 ]),
 ('tip', 'Kestirmeden gitmek işe yaramaz: bütün noktalardan geçmek gerekir. HUD sahnene **{N:Mini-carte}** ve **{N:Compteur de vitesse}** de ekle.'),

 ('h2', '4. Bitiş', 'arrivee'),
 ('p', '**{N:Quand un tour est fini}** olayı çizgiden her geçişte çalışır. 3 turdan sonra yarış biter:'),
 ('img', 'course/{langue}/arrivee.png', '3 turdan sonra: bir mesaj çıkar ve motor durur'),
 ('p', 'Kazanıp kazanmadığını öğrenmek için o anda **{N:Sa place}** değerine bak.'),

 ('h2', '5. Oyuncu pistten çıkıyor', 'piste'),
 ('p', 'Her saniye uzakta mı diye bakarız. 20 metreden uzaksa onu piste geri koyarız:'),
 ('img', 'course/{langue}/piste.png', 'Çölde mi kayboldun? Piste dönüş'),

 ('h2', 'Çalışmıyorsa', 'souci'),
 ('ul', [
  "**Sıra 0'da kalıyor**: **{N:Course (en boucle)}** ya da **{N:Course avec dépassements (en boucle)}** seçili bir **{N:Suivre le parcours}** düğümü olan en az bir rakip gerekir.",
  '**Rakipler rastgele gidiyor**: noktalar sırada değil. **{N:Objets de la scène}** listesine bak.',
  '**Bir rakip virajı kesiyor**: virajın ortasına bir nokta ekle.',
 ]),

 ('h2', 'Daha ileri gitmek için', 'plus'),
 ('p', '**{N:Exemples}** içinde “Çöl Motorları”nı aç: 3 rakibe karşı 3 tur, geri sayım, turbolar ve kendi düğmeleri. Her şey düğümlerle yapıldı. [3D sahnenin kamerası](guide:camera-3d) ve [Motor, toz ve lastik izleri](guide:objet#moteur) yardımlarını da oku.'),
]
