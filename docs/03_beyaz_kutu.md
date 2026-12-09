# 3. Beyaz kutu testleri ve kapsama

> Issue: #8, #9 · Sorumlu: beyaz kutu ve otomasyon (@elanur-kilic)

Ortam: Python 3.10.12, pytest 9.0.3, coverage 6.2, Linux 6.8. Test nesnesi: `sistemler/sepet.py` (değiştirilmedi).

## 3.1 pytest testleri

Dosya: `tests/test_sepet.py`. Bileşen 2'deki 75 test durumunun (TD-01 – TD-75) tamamı ve bu bölümde kod okunarak eklenen 5 test (TD-B01 – TD-B05) olmak üzere 80 test.

### Yazım kararları

| Karar | Neden |
|---|---|
| Her teknik için ayrı test fonksiyonu, değerler `pytest.mark.parametrize` ile | Rapordaki her tablo bir test fonksiyonuna karşılık gelir. Sınır değerlerinin her biri ayrı satır olduğu için hangisinin başarısız olduğu tek tek görünür. |
| Her parametre satırının kimliği (id) TD numarası | `pytest -v` çıktısında `test_bva_adet[TD-30]` gibi görünür; çıktı rapordaki tabloyla doğrudan eşleşir. |
| Her test fonksiyonunun docstring'inde TD aralığı ve gereksinim (Gx) | İzlenebilirlik: koddan gereksinime geri gidilebilir. |
| Sayısal sonuçlarda `==`, `pytest.approx` değil | G5 sonucun 2 ondalığa yuvarlanmasını istiyor. Doğru yuvarlanmış sonuç `139.90` sabitine birebir eşittir. `approx` kullansaydık yuvarlama yapılmasa da test geçerdi ve G5'e aykırılık gizlenirdi. |
| Geçersiz girdilerde `pytest.raises(ValueError)` | Gereksinim "tüm geçersiz girdiler için ValueError" diyor. Sistem başka tür bir hata fırlatırsa (ör. `AttributeError`) `pytest.raises(ValueError)` onu yakalamaz ve test başarısız olur. Bu bilinçli bir tercih (bkz. TD-22). |
| Başarısız testler silinmedi, `xfail` ile de işaretlenmedi | Her başarısız test bir hata kanıtıdır. `xfail` testi "geçti" gibi gösterir ve kanıtı gizler. |
| `from sepet import sepet_toplami` | Repodaki `conftest.py` `sistemler/` klasörünü içe aktarma yoluna ekliyor; dosyanın kendisinde yol ayarı yok. |

Çalıştırma: repo kök klasöründe `pytest -v`.

### Sonuçlar

Kanıt: `kanitlar/01_pytest_ilk_calistirma_kara_kutu.txt` (yalnızca TD-01 – TD-75), `kanitlar/05_pytest_son_calistirma.txt` (bütün testler).

| Çalıştırma | Test sayısı (sepet) | Geçen | Başarısız |
|---|---|---|---|
| İlk: kara kutu test durumları | 75 | 66 | 9 |
| Son: kara kutu + beyaz kutu ek testleri | 80 | 70 | 10 |

`tests/test_ornek.py` dosyasındaki 6 örnek test de her çalıştırmada geçti; yukarıdaki sayılara dahil değildir.

Başarısız testler (hata raporu adayları, Bileşen 7 için test yöneticisine iletilir):

| TD | Gereksinim | Girdi | Beklenen (gereksinime göre) | Gerçekleşen | Testi türeten teknik |
|---|---|---|---|---|---|
| TD-20 | G3, B1 | `[(150.0, 1)]`, `"indirim10"` | `ValueError` | 189.9 döndü (kupon kabul edildi) | Denklik payı DP-K6 |
| TD-22 | G3, B9 | `[(150.0, 1)]`, `10` | `ValueError` | `AttributeError: 'int' object has no attribute 'strip'` | Denklik payı DP-K8 |
| TD-26 | G1 | `[(0.0, 1)]`, `None` | `ValueError` | 39.9 döndü (fiyat 0 kabul edildi) | 2 değerli BVA (fiyat 0) |
| TD-30 | G1 | `[(1.0, 0)]`, `None` | `ValueError` | 39.9 döndü (adet 0 kabul edildi) | 2 değerli BVA (adet 0) |
| TD-43 | G3 | `[(200.0, 1)]`, `"INDIRIM10"` | 219.90 | 239.9 (indirim uygulanmadı) | 2 değerli BVA (ara 200,00) |
| TD-55 | G4 | `[(500.0, 1)]`, `"INDIRIM10"` | 450.00 | 489.9 (kargo eklendi) | 2 değerli BVA (500, INDIRIM10) |
| TD-56 | G4 | `[(500.01, 1)]`, `"INDIRIM10"` | 450.01 | 489.91 | 3 değerli BVA (500,01, INDIRIM10) |
| TD-66 | G4 | `[(250.0, 2)]`, `"INDIRIM10"` | 450.00 | 489.9 | Karar tablosu 2, S3 |
| TD-67 | G4 | `[(260.0, 2)]`, `"50TL"` | 470.00 | 509.9 | Karar tablosu 2, S3 |
| TD-B04 | G3 | `[(250.0, 1)]`, `" INDIRIM10 "` | `ValueError` | 264.9 (boşluklar silinip kupon kabul edildi) | Beyaz kutu, kod okuma (satır 24) |

Aynı kök nedene bağlı görünen başarısız testler (test yöneticisinin hata raporlarını gruplaması için öneri):
- TD-55, TD-56, TD-66, TD-67: kargonun indirim sonrası tutara göre belirlenmesi (G4). Tek hata raporu, dört kanıt.
- TD-20 ve TD-B04: kuponun karşılaştırmadan önce değiştirilmesi (harf büyütme ve boşluk silme). Belirtileri farklı olduğu için iki rapor da olabilir, tek rapor da.
- TD-26, TD-30, TD-43, TD-22: her biri ayrı bir hata.

## 3.2 Kapsama ölçümü

```
coverage run --branch --include=sistemler/sepet.py -m pytest
coverage report -m
coverage html -d kapsama/htmlcov
```

| Ölçüm | İlk çalıştırma (TD-01 – TD-75) | Ek testlerden sonra (TD-01 – TD-75, TD-B01 – TD-B05) |
|---|---|---|
| İfade kapsaması | 36 / 36 = %100 | 36 / 36 = %100 |
| Dal kapsaması | 28 / 28 = %100 (kısmi dal yok) | 28 / 28 = %100 (kısmi dal yok) |

Kanıt: `kanitlar/02_coverage_ilk_olcum.txt`, `kanitlar/06_coverage_son_olcum.txt`, HTML çıktısı `kapsama/htmlcov/index.html`.

`coverage report -m` çıktısında `Missing` sütunu boş, `BrPart` (kısmen kapsanan dal) 0'dır.

## 3.3 Kapsanmayan dallar için eklenen testler

Kara kutu test durumları tek başına %100 dal kapsamasına ulaştığı için kapsanmayan dal yoktur. Yönergedeki "dal kapsaması %100 değilse ek test yaz" adımı bu yüzden zorunlu değildir.

| Dal (satır) | Eklenen test | Gerekçe |
|---|---|---|
| — | — | Kapsanmayan dal yok (ilk ölçüm %100). |

Kod okunurken dal kapsamasının ölçmediği yerler fark edildi ve bunlar için 5 ek test yazıldı. Dal kapsaması bir `if` ifadesinin yalnızca bir kez doğru, bir kez yanlış olmasına bakar. `or` ile bağlanmış bir koşuldaki alt koşulların her birinin sonucu etkileyip etkilemediğini (koşul kapsaması) ölçmez. Satır 24 gibi dalsız satırların doğru çalışıp çalışmadığına da bakmaz.

| Test | Kod (satır) | Girdi | Beklenen | Gerekçe |
|---|---|---|---|---|
| TD-B01 | 15: `not isinstance(fiyat, (int, float))` | `[(100, 2)]`, `None` | 239.90 | Kara kutu testlerinde fiyat hep ondalıklıydı (`float`). Tam sayı fiyatın (B3: geçerli) `int` yolundan geçtiğini doğrular. |
| TD-B02 | 15: `isinstance(fiyat, bool)` | `[(True, 5)]`, `None` | `ValueError` | Bileşik koşulun ilk alt koşulu hiç doğru olmamıştı. Python'da `True` bir `int` sayılır; mantıksal değer fiyat olarak kabul edilmemelidir (B2/B3 varsayımının fiyata uzatılması). |
| TD-B03 | 17: `isinstance(adet, bool)` | `[(50.0, True)]`, `None` | `ValueError` | Aynı durum adet için. `True` 1'e eşit olduğu için bu kontrol olmasa sessizce 1 adet sayılırdı. |
| TD-B04 | 24: `kupon.strip().upper()` | `[(250.0, 1)]`, `" INDIRIM10 "` | `ValueError` | Satır 24'te dal yoktur, dal kapsaması bu satırın ne yaptığını hiç sorgulamaz. Kod kuponu karşılaştırmadan önce kırpıp büyütüyor. G3'e göre listede olmayan kupon `ValueError` vermeli; `" INDIRIM10 "` listedeki `INDIRIM10` ile aynı metin değildir. |
| TD-B05 | 11–19: `for` döngüsü | `[(50.0, 2), (-1.0, 1)]`, `None` | `ValueError` | Kara kutu testlerinde geçersiz ürün hep listenin ilk ve tek elemanıydı. Döngünün ilk geçerli üründen sonra da kontrolü sürdürdüğünü doğrular. |

Not: TD-B04'ün beklenen sonucu, 1.2'deki B1 ve B9 varsayımlarının doğal uzantısıdır (kupon listedeki metinle birebir aynı olmalı). 1.2'ye "baştaki/sondaki boşluk kırpılmaz" maddesinin eklenmesi önerilir. TD-B02 için de "mantıksal değer fiyat olarak geçersizdir" maddesi eklenmelidir.

Sonuç: Ek testler kapsama oranını değiştirmedi (zaten %100'dü), ama TD-B04 yeni bir hata kanıtı üretti.

## 3.4 Yorum: %100 dal kapsaması tüm hataları bulduğumuz anlamına gelir mi?

Hayır. Kendi sonuçlarımız bunu açıkça gösteriyor.

1. Hata bulmayan %100 kapsama. Kara kutu test durumlarından yalnızca geçen 13 tanesini seçip (TD-01, 03, 04, 06, 08, 10, 13, 15, 19, 59, 60, 61, 63) kapsamayı ölçtük. Sonuç %100 ifade ve %100 dal kapsaması çıktı, 13 testin hepsi geçti (kanıt: `kanitlar/03_...` ve `kanitlar/04_...`). Yani bu testler kodun her satırını ve her dalını çalıştırdığı hâlde bulunan hataların (TD-20 ve TD-B04 ayrı sayılırsa 7 hata) hiçbirini göstermedi. Kapsama "kod çalıştı mı" sorusunu cevaplar, "sonuç doğru mu" sorusunu cevaplamaz.

2. Sınırdaki hatalar. Satır 15'teki fiyat kontrolü TD-13 (fiyat −5, hata verir) ve TD-01 (fiyat 50, geçer) ile iki yönde de çalıştırıldı; dal kapsaması tamdır. Ama hata yalnızca fiyat tam 0 olduğunda görünür (TD-26). Aynı durum adet kontrolü (satır 17, adet 0 → TD-30) ve INDIRIM10 eşiği (satır 29, ara tam 200,00 → TD-43) için de geçerli. Bu hataları dal kapsaması değil, sınır değer analizi buldu.

3. Değer birleşimine bağlı hatalar. Satır 41'deki kargo kararı iki yönde de kapsandı. Hata ise yalnızca "indirim öncesi ara toplam 500 veya üzeri, indirim sonrası 500'ün altı" birleşiminde ortaya çıkıyor (TD-55, TD-56, TD-66, TD-67). Bunu karar tablosu 2'nin birleştirilen sütun testleri ve BVA buldu.

4. Dalsız satırlar. Satır 24 (`kupon.strip().upper()`) her kuponlu testte çalışır ve dal içermez. Kuponun harf büyüklüğünü ve boşluklarını değiştirmesi bir mantık hatasıdır, ama kapsama bunu hiçbir zaman "eksik" olarak göstermez (TD-20, TD-B04).

5. Yazılmamış kod. Kuponun metin olup olmadığını kontrol eden bir dal kodda hiç yok. Bu yüzden metin olmayan kupon `ValueError` yerine `AttributeError` fırlatıyor (TD-22). Kapsama yalnızca var olan kodu ölçer; eksik bir kontrolün yokluğunu ölçemez.

Özetle %100 dal kapsaması gerekli ama yeterli değil. Hataları bulan, beklenen sonucu gereksinimden alan kara kutu teknikleri (özellikle BVA ve karar tablosu) oldu. Beyaz kutu analizi ise kodu okurken TD-B04'ü bulmamızı sağladı.
