# Çizgi belgesel rehberi

Video modeli kullanmadan çizgi belgesel yapmanın yolu. Resimleri yapay zekâ çizer, hareketi kod verir. Bu depo, 10 dakika 31 saniyelik bir belgeseli yaparken tuttuğumuz notların kısa hâli: ne yaptık, nerede yanıldık, hangi promptları yazdık.

- **Belgesel:** [Five Days](https://youtu.be/niXX9QeuTCA) (İngilizce)
- **Nasıl yaptığımızı anlattığım video:** [YouTube](https://youtu.be/5yfm_UBJgYA)

![Üstte düzgün kalem, altta lastik gibi bükülen kalem](ornek/onizleme.jpg)

*Üst sıra doğrusu, alt sıra ilk yaptığımız hata: elin her noktası ayrı kayınca kalem de bükülüyor. İkisini de `ornek/` klasöründen kendin çıkarabilirsin.*

## Ajanına nasıl öğretirsin

1. Bu depoyu bilgisayarına indir.
2. Klasörü Claude Code, Codex ya da kullandığın başka bir ajanla aç.
3. Şunu yaz:

```text
AGENTS.md dosyasını oku. [KONU] hakkında kısa bir çizgi belgesel yapmak istiyorum.
Bütün filme girişme. Önce aynı sahneyi dört farklı tarzda çizdir, ben birini seçeyim.
Sonra o sahneyi 6 saniye oynat, bana göster.
```

Ajanın bir resim çizme aracına ihtiyacı var. Biz Codex'in kendi resim aracını kullandık. Anlatan ses için ElevenLabs kullandık. İkisi de senin kendi hesabından çalışır; bu depoda hesap ya da anahtar yok.

## Önce örneği çalıştır

Yapay zekâya ve ekran kartına ihtiyacı yok. Python yeter.

```text
pip install -r requirements.txt
cd ornek
python make_layers.py
python animate.py
```

`ornek/out/scene.mp4` çıkar: masada imza atan bir kedi, sönen bir lamba, 6 saniye. Bizim bilgisayarda yaklaşık bir dakika sürdü.

| Komut | Ne yapar |
|---|---|
| `python animate.py --frame 2.9` | Yalnız o saniyenin resmini çıkarır |
| `python animate.py --rubber` | Kalemi lastik gibi bükülen hatalı hâli |
| `python check.py out/scene.mp4` | Telefonda karanlık kalan ya da donuk duran saniyeleri yazar |

Örnekteki kediyi, odayı ve şehri kod çiziyor ki hiçbir hesap açmadan deneyebilesin. Gerçek filmde bu üç resmi yapay zekâ çizdi. Kendi resimlerini `ornek/layers/` içine aynı ad ve aynı boyla koyup gözün, elin ve pencerenin yerini `scene.json` içinde yazarsan senin karakterin oynar. Oda ile şehir 1600x900, karakter 900x820.

## Bizde ne kadar sürdü

| Ne | Kaç |
|---|---|
| Fikirden 31 saniyelik demoya | 1 saat 56 dakika |
| Fikirden bitmiş filme | 8 saat 22 dakika |
| Filmdeki sahne | 145 |
| Bir resmin çizilmesi | 53-113 saniye |
| Demonun bütün karelerinin çıkması (744 kare) | 3 dakika 26 saniye, ekran kartı kullanmadan |
| Anlatan ses | üç aday için 747, bütün film için 4.353 ElevenLabs kredisi |
| İstenen düzeltme | 49: görüntüye 32, sese 17 |

Tek başına bir ajan yapmadı. Biri kodu yazdı, biri yönetmen oldu, yedi ajan sahneleri paylaştı. Tarzı, sesi ve açılışı insan seçti.

## İçinde ne var

| Dosya | Kime |
|---|---|
| [AGENTS.md](AGENTS.md) | Ajanın okuyacağı ana dosya: baştan sona yöntem |
| [PROMPTLAR.md](PROMPTLAR.md) | Kullandığımız promptlardan örnekler |
| [HATALAR.md](HATALAR.md) | Çıkan hatalar, nedenleri, çözümleri |
| [ornek/](ornek/) | Kendi başına çalışan küçük örnek |
| [CLAUDE.md](CLAUDE.md) | Claude Code'u AGENTS.md dosyasına yönlendirir |

## Neler yok

- Belgeselin çizimleri, film parçaları, sesi, müziği ve kodu burada değil.
- Ağız eşlemesi yok. Karakterler konuşmuyor, hikâyeyi anlatıcı anlatıyor.

## Lisans

[MIT](LICENSE). Kullanabilir, değiştirebilir, kendi işine katabilirsin; lisans yazısını dosyada tutman yeter.
