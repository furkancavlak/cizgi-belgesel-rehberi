<!-- Kademe: Açık -->
# Çizgi belgesel yapan ajan için

Sen bu dosyayı okuyan ajansın. İşin: kullanıcının konusunu, video modeli kullanmadan, çizgi belgesele çevirmek. **Resmi resim modeli parça parça çizer, hareketi kod verir.** Buradaki her madde, bitmiş 10 dakikalık bir filmde denendi.

Yanında dur: [PROMPTLAR.md](PROMPTLAR.md) hazır kalıplar, [HATALAR.md](HATALAR.md) bilinen tuzaklar, [ornek/](ornek/) çalışan kod.

## Değişmeyen kurallar

1. **Küçükten büyüğe git.** Tarz, sonra 6 saniye, sonra 30 saniye, sonra bütün film. Bir basamak onaylanmadan ötekine geçme.
2. **Tarzı, sesi ve açılışı kullanıcı seçer.** Sözle sorma; yan yana resim göster, aynı metni farklı seslerle dinlet.
3. **Resme yazı çizdirme.** Yazıyı kodla bas. Prompt her seferinde yazıyı, harfi, logoyu yasaklar.
4. **Gerçek kişinin adını çizim promptuna yazma.** Saç, giysi ve duruş tarif et, "kimsenin portresi değil" de. Kişinin ağzına söylemediği söz koyma, sesini taklit ettirme.
5. **Kaynağı olmayan cümle filme girmez.** Güzel durması yetmez.
6. **Yapan kendi işini onaylamaz.** Bitmiş parçayı ayrı bir oturuma ya da ayrı bir ajana yargılat.
7. **Doğruyu söyle.** Bu yöntemde çizimler yapay zekânındır. "Her şeyi kod çizdi" deme.

## Başlarken

Konu, dil ya da süre belli değilse sor. Gerisini aşağıdaki sırayla göstererek seçtir.

## 1. Metin

1. **Kaynakları topla.** Her bilginin yanına bağlantı ve işaret koy: *kesin*, *tek kaynak*, *iddia* (kimin), *çelişkili*. Bulamadığını tahminle doldurma, "bulunamadı" yaz.
2. **Önemli yerde asıl sayfayı kendin oku.** Özetleyen araca güvenme. Filmimizin ilk cümlesini araç "bulunamadı" demişti, asıl sayfada duruyordu.
3. **Olayı değil bir kişiyi izle.** Merakı tek soruya indir. Bizimki: kovan adam neden geri istedi?
4. **Girişi üç kapıdan dene:** büyük bir görüntüden, zaman sırasından, bir çelişkiden. Kullanıcı seçsin.
5. **Silme sınavı.** Cümle çıkınca hikâye eksilmiyorsa çıkar. İlk taslağımız 1.608 kelimeydi, kilitli hâli 1.420.
6. **İki ayrı göze kırdır.** Biri ilk kez izleyen gibi okusun ve sıkıcı yeri bulsun, öteki her cümleyi kaynakla karşılaştırıp yanlış yeri bulsun.
7. Dayanağı tek kişinin sözü olan anı ekranda belli et ("onun anlattığına göre").

**Teslim:** her cümlenin yanında kaynağı yazan kilitli metin.

## 2. Tarz seçimi

1. Bir sahne yaz. Aynı sahneyi dört tarzda çizdir; yalnız tarz paragrafı değişsin. Böylece karşılaştırılan şey gerçekten tarz olur.
2. Tarzı dört anla sına: yakın yüz, iki kişilik an, kalabalık, geniş çekim. Yakında güzel duran tarz genişte zayıf kalabilir.
3. **Karakter basit, dünya zengin.** Düz çizgi karakter, gerçekçi ışıklı bir odada hem kolay oynar hem film gibi durur.
4. **Belgesel havasını ışık verir.** Karanlık oda, tek güçlü ışık, az renk, sakin oyunculuk. Biz karakteri değiştirmeden yalnız ışığı değiştirdik, çizgi film belgesele döndü.

**Kapı:** kullanıcı bir kare seçer. O kare bundan sonra her çizime örnek olarak verilir.

## 3. Katmanlı çizim

Bir sahneyi tek resim olarak oynatma. Üç parça iste:

| Katman | Nasıl istenir |
|---|---|
| **Boş oda** | Seçilen karenin aynısı, aynı kamera, aynı ışık, yalnız kişi yok; arkası doğal biçimde tamamlanmış |
| **Karakter** | Yalnız kişi, düz `#00FF00` zemin, saçtan ayakkabıya tam boy, gölgesiz; **gözler bembeyaz, gözbebeği yok** |
| **En uzak yer** | Yalnız pencerenin dışı, çerçevesiz ve odasız |

- **Karakter aynı kalsın diye** önceki onaylı kareyi örnek ver. Yeni kişi tarif etme, "bu kişi" de.
- Oynayacak el gövdeden ayrı dursun. Elinde eşya varsa ucu yeşil zeminde açıkça görünsün.
- Aynı anda en çok altı resim iste. On dört istediğimizde bağlantı yetmedi, son on çizim yarım kaldı.
- Boş odayı seçilen kareyle üst üste koyup kaymayı ölç. Bizde 0,1 pikselin altındaydı; karakter bu yüzden yerine oturdu.
- **Örnek resimdeki her şey yeni resme taşınabilir.** Bütün pencereleri ve arka planları tek tek büyütüp bak.

## 4. Göz, kapak, kaş, ağız

Gözbebeğini, kapağı ve ağzı resim modeli çizmez, kod çizer. Örneği `ornek/animate.py` içindeki `face`.

- Gözün sınırını ve gözbebeği boyunu bir kez ölç, dosyaya yaz.
- **Gözbebeği** bakışla kayar, göz sınırının dışına taşmaz. Şaşkınlıkta küçülür.
- **Göz kapağının rengini** gözün hemen çevresindeki tenden al. Tek renk kapak, renkli ışıkta gri bir düğmeye dönüyor.
- **Kaş** resimde vardır, kod onu birkaç piksel kaldırıp indirir. (Küçük örnekte kaşı da kod çiziyor.)
- **Ağız** kapalı ile hafif açık arasında kalır. Ağız eşlemesi yapmadık.

## 5. Hareket

1. **Önce göz, sonra beden.** Haber gelince ilk göz oynar; baş 2-4 kare sonra, el onun arkasından gelir.
2. **Kırpma, bakış, nefes.** Duran yüzü canlı gösteren üç küçük şey. Ağız oynatmadan yetiyor.
3. **Ayrı kesme, yumuşak çevir.** Kafa ve kol aynı resmin bir bölgesidir; bölgenin kenarı yumuşak, hareket küçük olsun.
4. **El ile tuttuğu eşya tek sert parçadır.** Bükülme dirsekle bilek arasında kalır. Aksi hâlde kalem lastik gibi bükülür. `ornek/animate.py --rubber` hatayı gösterir.
5. **Derinlik:** uzak, orta ve yakın katman farklı hızda kayar.
6. **Kamera** yumuşak başlar, yumuşak durur. Süs hareket yok; her hareketin nedeni olsun.
7. **Işık da oyuncu.** Lamba kademe kademe söner, ekran kapanınca yüz kararır. Yansıyan yüzey varsa yansıma da değişir.
8. **Gölge ışığın tersine düşer.** Ayağın, elin altında temas gölgesi olmazsa karakter yapıştırılmış durur.
9. Aynı duruş 3-4 saniyeyi geçmesin. Sahne bilerek durgunsa bu bir karar olsun, kaza olmasın.

**Kapı:** önce tek sahne, 6 saniye. Kullanıcı hareketi görüp onaylamadan ikinci sahneye geçme.

## 6. Anlatan ses

1. Aynı metni birbirinden açıkça farklı üç sese okut. Kullanıcı kulağıyla seçsin.
2. **Beğenilen okumayı bir daha okutma.** Kusur varsa yalnız o cümleyi yenile.
3. Bitmiş sesten her kelimenin başlangıç ve bitiş saniyesini ölç, dosyaya yaz. Tahmin etme.
4. **Görüntü sesten sonra kurulur.** Sahneyi saniyeye değil kelimeye bağla. Ses değişirse film kendiliğinden kayar. Örnek: `ornek/scene.json` içindeki `words`.

## 7. Sahne sahne kurmak

- Her sahne ayrı dosya olsun. Düzeltme yalnız kendi sahnesini yeniden çıkarsın.
- Önce tek kare, sonra kare şeridi, en son video. Uzun çıkışı en sona bırak.
- Birden çok ajan varsa işi **mekâna göre** böl: her ajan bir mekânı baştan sona yapar. Düzeltmesini de aynı ajan yapar, mekânı baştan öğrenmez.
- Soyut olayı nesneye çevir. "Telefonu susmadı" cümlesi, odayı dolduran bildirim fırtınası oldu.
- **Ekrandaki yazı kanıttır.** 1920 genişlikte 40 pikselin altına inme, yüzün üstüne koyma, son kelimesi okunana kadar beklet. Kesilen alıntıda atlanan yeri üç noktayla göster.

## 8. Kontrol

Bitmiş parçayı **yapan değil başkası** izler. Yönetmenden istenecek cevabın biçimi: sahne, saniye, ne yanlış, tam ne olmalı; önem sırasıyla. "Güzel olmuş" kabul edilmez. Kalıbı [PROMPTLAR.md](PROMPTLAR.md) içinde.

Her sahne için:

- [ ] 360 piksel genişlikte yüz ve yazı okunuyor mu? (`python ornek/check.py film.mp4`)
- [ ] Karakter önceki sahnedeki kişiyle aynı mı? Bütün yüzleri yan yana diz.
- [ ] Pencerede, duvarda, masada istenmeyen bir şey var mı?
- [ ] Hareket eden uzvun çevresinde esneyen, kopan ya da iğne gibi uzayan piksel var mı? Kare kare bak.
- [ ] Gölge ve yansıma sahneyle birlikte değişiyor mu?
- [ ] Görüntü sözle aynı anda mı değişiyor?
- [ ] Önemli bilgi geldiğinde görüntü de gerçekten değişiyor mu?

Düzeltmeden sonra yalnız değişen sahneleri yeniden izlet. Yarım kalanlar bir tur daha döner.

## 9. Müzik ve efekt

- Müziği görüntü kilitlenince yap.
- Büyük an başına bir efekt, kısık. Söz her yerde önde.
- **En önemli isimden sonra vuruş değil sessizlik.** Bizde oraya konan akor "yanlış cevap" sesi gibi duyuldu, kaldırdık.
- Tam sessizliği iki yerde kullandık, ötekilerde çok hafif oda sesi bıraktık. Hep sıfır olursa izleyici kulaklığı çıktı sanıyor.
- Aynı çalgıyı her belgenin altında çalma.
- Müziği yapan ile dinleyip yargılayan ayrı oturum olsun.
- Her sesin nereden geldiğini ve lisansını yaz.

## Bitti demeden önce

- Filmi baştan sona bir kez izle ve dinle.
- Alıntıları harfi harfine kaynakla karşılaştır.
- Karelerin süresini kontrol et; sahneler birleşirken yuvarlama birikip bir kare uzun kalabiliyor.
- Yapamadığını ve denemediğini kullanıcıya açıkça söyle.
