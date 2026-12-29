# Çıkan hatalar ve çözümleri

Hepsi filmi yaparken başımıza geldi.

## Çizim

| Ne gördük | Neden | Çözüm |
|---|---|---|
| San Francisco'daki odanın penceresinde Eyfel Kulesi | Örnek verdiğimiz Las Vegas oteli resminde kopya kule vardı, model onu da taşıdı | Kodla sildik. Yarım saat sonra ofis penceresinde yine çıktı; bütün pencereleri tek tek büyütüp baktık |
| İlk karakter bilinen çizgi filmlere benziyordu | Göz, kafa ve saç tarifi genel kalmıştı | Tarifi baştan yazdık, "bilinen hiçbir çizgi filme benzemeyen özgün tasarım" dedik |
| Öğlen geçen sahne geceye döndü | Karanlık istedik, model saati de değiştirdi | Perdeyi kapattık, kenarından gün ışığı sızdırdık. Karanlık isterken saati ayrıca yaz |
| Pencerede ikinci bir laptop | Şehir katmanını odanın resminden kesmiştik, laptopun kenarı da geldi | En uzak katmanı ayrıca çizdirdik |
| Saçın kenarı yeşile kaçtı | Yeşil zeminden kalan renk | Kenardaki yeşili kodla öteki iki renge indirdik (`key_green`) |
| Son on çizim yarım kaldı | On dört resmi aynı anda istedik | Aynı anda en çok altı |

## Hareket

| Ne gördük | Neden | Çözüm |
|---|---|---|
| İmza atarken kalem lastik gibi büküldü | Elin her noktası ayrı kayıyordu | El ile kalem tek sert parça, bükülme ön kolda. Örnekte `--rubber` ile görürsün |
| İmza atan el başkasının gibiydi | El başka bir ışıkta çizilmişti, ten daha koyuydu | Ten rengini sonraki sahneden ölçüp ele verdik |
| Göz kırpınca kapak gri bir düğme oldu | Kapak tek renkti, yüz telefon ışığında renk renkti | Kapağın rengini gözün çevresindeki tenden aldık |
| Ayakkabıdan siyah bir iğne çıktı | Bacak oynarken iki bacağın arasındaki pikseller esnedi | Ancak kare kare bakınca görülüyor; hareketli yerleri öyle kontrol et |
| Bir sahne ölü duruyordu | Neredeyse hiçbir piksel değişmiyordu | Ölçtük: 91 kare geçişinden 74'ünde hareket yoktu. Yakından başlatıp genişlettik |
| Gölge ışığa doğru uzuyordu | Işığın yönüne bakmadan gölge koymuştuk | Işık karşıdaysa gölge bize doğru gelir |
| Masadaki yansımada giden insanlar duruyordu | Ekran değişiyordu, yansıma çizimde donuktu | Yansımayı ekranın kendisinden ürettik |
| Bildirimler tavanda beyaz bir lekeye döndü | Balonlar büyük ve hepsi parlaktı | Küçülttük, arkadakileri soldurduk |

## Telefonda izleme

| Ne gördük | Neden | Çözüm |
|---|---|---|
| Altı sahne telefonda simsiyahtı | Büyük ekranda güzel duruyordu | Her sahnenin parlaklığını 360 piksele küçültüp ölçtük (`check.py`) |
| Kaynak yazıları kayboluyordu | Küçük etiketlerdi | Üçte bir büyüttük |
| Ağlayan kadın karınca gibi kalmıştı | Sahne çok uzaktandı | Kamera iki kişiye yaklaştı |
| Alıntının son kelimesi altı kare görünüp siliniyordu | Sayfa, görüntünün kesildiği yerde değişiyordu | Sayfayı cümlenin nefes yerinde değiştirdik |

## Bilgi

| Ne gördük | Neden | Çözüm |
|---|---|---|
| İlk karelerde yanlış bir ayrıntı vardı | Vikipedi'deki bilgi, kişinin kendi yazısıyla çelişiyordu | Asıl kaynağı okuyup resmi düzelttik |
| İmza sayısı kaynaktan kaynağa değişti | 738, 745, "700'den fazla" | Filmde "700'den fazla" dedik |
| Taslağa uydurma bir ayrıntı girdi | Cümle güzel duruyordu | Dayanağı yoktu, çıkardık |
| Bir tarih yanlış şey söylüyordu | Kaynak yalnız ifadenin mahkemede oynatıldığı ayı veriyordu | Yazıyı "mahkemede oynatıldı" yaptık |
| İki yarım alıntı tek cümle gibi okunuyordu | Alt alta gelmişti | Araya üç nokta koyduk |

## Ses ve çıkış

| Ne gördük | Neden | Çözüm |
|---|---|---|
| Önemli isimden sonra "yanlış cevap" sesi | Oraya bir akor konmuştu | Yerine sessizlik |
| Sessiz kalacak 14 saniyeye bir piyano notası girdi | Kural sonradan değişti, çalışan oturuma haber geç gitti | Kural değişince çalışan herkese hemen yaz |
| Kapı görüntüden önce kapanıyordu | Ses 14 ve 28 kare erken geliyordu | Efekti görüntüdeki kareye oturttuk |
| Film 2,8 GB oldu | Her karede değişen ince gren sıkışmıyor | Greni azalttık, sıkıştırma ayarını değiştirdik |
| Bir kare 83 milisaniye durdu | 145 sahnenin süresi birleşirken yuvarlama birikti | Son çıkışta her karenin zamanını baştan yazdık |
