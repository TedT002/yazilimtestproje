# 2. Kara kutu test tasarımı

> Issue: #4–#7 · Sorumlu: kara kutu (@TedT002)

Bu bölümdeki bütün test durumları yalnızca G1–G5 gereksinimlerinden ve [1.2 Belirsizlikler ve varsayımlar](01_test_esasi.md#12-belirsizlikler-ve-varsayımlar) tablosundan türetilmiştir; `sistemler/sepet.py` koduna bakılmamıştır. Beklenen sonucu kodun ne yaptığı değil, gereksinim belirler.

Sistem 6 durum içermediği için durum geçiş testi uygulanmaz; yönerge gereği karar tablosu iki ayrı kural grubu için yapılmıştır (2.3 kupon ve indirim, 2.4 kargo).

### Ortak bilgiler

- Test edilen fonksiyon: `sepet_toplami(urunler, kupon=None) -> float`
- Ön koşul Ö1 (bütün test durumları için): `sistemler/sepet.py` içe aktarılabilir durumda. Fonksiyon durum tutmadığı için test durumları birbirinden bağımsızdır ve herhangi bir sırayla çalıştırılabilir.
- Girdi sütununda ürün listesi ve kupon Python yazımıyla verilmiştir: `[(birim fiyat, adet), ...]`, kupon `None` ise kupon verilmemiştir.
- Beklenen sonuç ya 2 ondalık basamaklı genel toplam (TL) ya da `ValueError` fırlatılmasıdır.
- Kısaltmalar: VE = `ValueError` fırlatılır, ara = ara toplam, kargo = 39,90 TL veya 0 TL.
- Her test durumu şu alanları içerir: kimlik, ilgili test koşulu (TK), ön koşul, girdi, beklenen sonuç. Test koşulları için bkz. [1.3 Test koşulları](01_test_esasi.md#13-test-koşulları).

---

## 2.1 Denklik payları

Neden: Bir paydaki her değerin sistem tarafından aynı şekilde işlenmesi beklenir; bu yüzden her paydan bir temsilci değer test etmek yeterlidir.

Tasarım kuralı: Geçerli paylar aynı test durumunda birleştirilebilir (bir test durumu birden fazla geçerli payı kapsayabilir). Geçersiz paylar ise her test durumunda tek başına denenir, diğer bütün girdiler geçerli tutulur. Neden: İki geçersiz değer aynı anda verilirse sistem birini yakalayıp `ValueError` fırlattığında diğerinin hiç kontrol edilip edilmediği anlaşılamaz (hata maskeleme).

### 2.1.1 Paylar

| Girdi | Pay | Tanım | Tür | Temsilci değer |
|---|---|---|---|---|
| Sepet (`urunler`) | DP-S1 | En az bir ürün içeren liste | Geçerli | `[(50.0, 2)]` |
| | DP-S2 | Boş liste | Geçersiz | `[]` |
| | DP-S3 | Liste değil | Geçersiz | `None` |
| Ürün | DP-U1 | 2 elemanlı `(birim fiyat, adet)` çifti | Geçerli | `(50.0, 2)` |
| | DP-U2 | Eleman sayısı 2 değil | Geçersiz | `(50.0,)`, `(50.0, 2, 1)` |
| | DP-U3 | Çift değil (tek değer) | Geçersiz | `50.0` |
| Birim fiyat | DP-F1 | Sayı ve > 0 | Geçerli | `50.0` |
| | DP-F2 | Sayı ve ≤ 0 | Geçersiz | `-5.0` |
| | DP-F3 | Sayı değil | Geçersiz | `"50"` |
| Adet | DP-A1 | Tam sayı ve 1 ≤ adet ≤ 99 | Geçerli | `2` |
| | DP-A2 | Tam sayı ve adet < 1 | Geçersiz | `-3` |
| | DP-A3 | Tam sayı ve adet > 99 | Geçersiz | `150` |
| | DP-A4 | Tam sayı olmayan sayı | Geçersiz | `2.5` |
| | DP-A5 | Sayı değil | Geçersiz | `"2"` |
| Kupon | DP-K1 | Kupon yok | Geçerli | `None` |
| | DP-K2 | `INDIRIM10` | Geçerli | `"INDIRIM10"` |
| | DP-K3 | `50TL` | Geçerli | `"50TL"` |
| | DP-K4 | `KARGOBEDAVA` | Geçerli | `"KARGOBEDAVA"` |
| | DP-K5 | Listede olmayan metin | Geçersiz | `"INDIRIM20"` |
| | DP-K6 | Listedeki kuponun farklı harf büyüklüğüyle yazımı | Geçersiz | `"indirim10"` |
| | DP-K7 | Boş metin | Geçersiz | `""` |
| | DP-K8 | Metin veya `None` değil | Geçersiz | `10` |
| Ara toplam (türetilmiş girdi) | DP-T1 | 0 < ara < 100 | Geçerli | 45,00 |
| | DP-T2 | 100 ≤ ara < 200 | Geçerli | 100,00 – 110,00 |
| | DP-T3 | 200 ≤ ara < 300 | Geçerli | 250,00 |
| | DP-T4 | 300 ≤ ara < 500 | Geçerli | 360,00 |
| | DP-T5 | ara ≥ 500 | Geçerli | 600,00 |
| Genel toplam (çıktı) | DP-O1 | Hesaplanan tutar en fazla 2 ondalıklı, yuvarlama gerekmez | Geçerli | 139,90 |
| | DP-O2 | Hesaplanan tutar 2'den fazla ondalıklı, yuvarlama gerekir | Geçerli | 49,904 → 49,90 |

Notlar:
- Ara toplam doğrudan verilen bir parametre değildir, fiyat × adet ile oluşur; ancak kupon ve kargo davranışı onun aralığına göre değiştiği için ayrı bir girdi gibi paylara ayrılmıştır. Aralık sınırları G3 (100, 200, 300) ve G4 (500) eşikleridir. Geçerli ürünlerle ara toplam 0 veya negatif olamaz, bu yüzden geçersiz ara toplam payı yoktur.
- DP-K6 aslında DP-K5'in özel bir hâlidir (listede olmayan metin). Ayrı pay yapılmasının nedeni: G3'te harf duyarlılığı açıkça vurgulanmış ve hata olasılığı yüksek bir nokta olması (bkz. B1).
- DP-F2'deki 0 değeri ve DP-A2/DP-A3'teki 0, 100 değerleri sınır değerdir; bunlar 2.2'de ayrıca test edilir.
- Çıktı payları (DP-O1, DP-O2), G5'teki yuvarlama kuralının gerçekten çalıştığını görmek için eklenmiştir.

### 2.1.2 Test durumları

| TD | TK | Ön koşul | Girdi (`urunler`, `kupon`) | Kapsanan paylar | Beklenen sonuç |
|---|---|---|---|---|---|
| TD-01 | TK-07, TK-14, TK-15, TK-17 | Ö1 | `[(50.0, 2)]`, `None` | S1, U1, F1, A1, K1, T2, O1 | 139.90 (ara 100 + kargo 39,90) |
| TD-02 | TK-08, TK-09, TK-17 | Ö1 | `[(80.0, 2), (45.0, 2)]`, `"INDIRIM10"` | K2, T3 | 264.90 (ara 250 − 25 + 39,90) |
| TD-03 | TK-10, TK-17 | Ö1 | `[(120.0, 3)]`, `"50TL"` | K3, T4 | 349.90 (ara 360 − 50 + 39,90) |
| TD-04 | TK-08, TK-11 | Ö1 | `[(30.0, 2), (25.0, 2)]`, `"KARGOBEDAVA"` | K4 | 110.00 (ara 110, kargo 0) |
| TD-05 | TK-07, TK-15 | Ö1 | `[(45.0, 1)]`, `None` | T1 | 84.90 |
| TD-06 | TK-07, TK-15 | Ö1 | `[(150.0, 4)]`, `None` | T5 | 600.00 (ara 600, kargo 0) |
| TD-07 | TK-18 | Ö1 | `[(10.004, 1)]`, `None` | O2 | 49.90 (49,904 yuvarlanır) |
| TD-08 | TK-01 | Ö1 | `[]`, `None` | S2 | VE |
| TD-09 | TK-02 | Ö1 | `None`, `None` | S3 | VE |
| TD-10 | TK-02 | Ö1 | `[(50.0,)]`, `None` | U2 (eksik eleman) | VE |
| TD-11 | TK-02 | Ö1 | `[(50.0, 2, 1)]`, `None` | U2 (fazla eleman) | VE |
| TD-12 | TK-02 | Ö1 | `[50.0]`, `None` | U3 | VE |
| TD-13 | TK-03 | Ö1 | `[(-5.0, 2)]`, `None` | F2 | VE |
| TD-14 | TK-04 | Ö1 | `[("50", 2)]`, `None` | F3 | VE |
| TD-15 | TK-05 | Ö1 | `[(50.0, -3)]`, `None` | A2 | VE |
| TD-16 | TK-05 | Ö1 | `[(50.0, 150)]`, `None` | A3 | VE |
| TD-17 | TK-06 | Ö1 | `[(50.0, 2.5)]`, `None` | A4 | VE |
| TD-18 | TK-06 | Ö1 | `[(50.0, "2")]`, `None` | A5 | VE |
| TD-19 | TK-12 | Ö1 | `[(150.0, 1)]`, `"INDIRIM20"` | K5 | VE |
| TD-20 | TK-13 | Ö1 | `[(150.0, 1)]`, `"indirim10"` | K6 | VE |
| TD-21 | TK-12 | Ö1 | `[(150.0, 1)]`, `""` | K7 | VE |
| TD-22 | TK-12 | Ö1 | `[(150.0, 1)]`, `10` | K8 | VE |

DP-U2 için iki test durumu (eksik ve fazla eleman) yazıldı. Kapsama için biri yeterli olsa da iki yönün farklı kod yollarıyla kontrol edilme ihtimali olduğundan ikisi de eklendi.

### 2.1.3 Denklik payı kapsama oranı

Denklik payı kapsama oranı = en az bir test durumunca kapsanan pay sayısı / toplam pay sayısı

| Girdi | Pay sayısı | Kapsanan | Kapsayan test durumları |
|---|---|---|---|
| Sepet | 3 | 3 | S1: TD-01 (ve tüm geçerli TD'ler), S2: TD-08, S3: TD-09 |
| Ürün | 3 | 3 | U1: TD-01, U2: TD-10, TD-11, U3: TD-12 |
| Birim fiyat | 3 | 3 | F1: TD-01, F2: TD-13, F3: TD-14 |
| Adet | 5 | 5 | A1: TD-01, A2: TD-15, A3: TD-16, A4: TD-17, A5: TD-18 |
| Kupon | 8 | 8 | K1: TD-01, K2: TD-02, K3: TD-03, K4: TD-04, K5: TD-19, K6: TD-20, K7: TD-21, K8: TD-22 |
| Ara toplam | 5 | 5 | T1: TD-05, T2: TD-01, TD-04, T3: TD-02, T4: TD-03, T5: TD-06 |
| Genel toplam | 2 | 2 | O1: TD-01, O2: TD-07 |
| Toplam | 29 | 29 | |

Denklik payı kapsama oranı = 29 / 29 = %100 (geçerli paylar 15/15, geçersiz paylar 14/14).

Minimum test sayısı açısından: 7 geçerli test durumu bütün geçerli payları, 15 geçersiz test durumu bütün geçersiz payları kapsar (DP-U2 iki kez denendiği için 14 değil 15).

---

## 2.2 Sınır değer analizi

Neden: Hatalar en sık payların kenarlarında (ör. `>=` yerine `>` yazılması) ortaya çıkar. Sınır değer analizi yalnızca sıralı girdilere uygulanır; kupon metni sıralı olmadığı için BVA dışındadır.

Tanımlar:
- Sınır değer: bir payın en küçük veya en büyük değeri.
- 2 değerli BVA: her sınır için sınır değerin kendisi ve komşu paydaki en yakın değer test edilir.
- 3 değerli BVA: her sınır değer ve onun iki yanındaki komşuları test edilir.
- Adım: tam sayılar (adet, sepet uzunluğu) için 1. Para tutarları (birim fiyat, ara toplam) için en küçük anlamlı para birimi olan 0,01 TL (1 kuruş) seçildi (bkz. B5).

### 2.2.1 Sınırlar ve BVA değerleri

| Girdi | Paylar | Sınır değerler | 2 değerli BVA | 3 değerli BVA |
|---|---|---|---|---|
| Sepet uzunluğu | 0 (geçersiz) / ≥ 1 (geçerli) | 0, 1 | 0, 1 | 0, 1, 2 (0'ın alt komşusu −1 olanaksız) |
| Birim fiyat | ≤ 0 (geçersiz) / > 0 (geçerli) | 0, 0,01 | 0, 0,01 | −0,01, 0, 0,01, 0,02 |
| Adet (alt) | ≤ 0 (geçersiz) / 1–99 (geçerli) | 0, 1 | 0, 1 | −1, 0, 1, 2 |
| Adet (üst) | 1–99 (geçerli) / ≥ 100 (geçersiz) | 99, 100 | 99, 100 | 98, 99, 100, 101 |
| Ara toplam, KARGOBEDAVA eşiği | < 100 / ≥ 100 | 99,99, 100,00 | 99,99, 100,00 | 99,98, 99,99, 100,00, 100,01 |
| Ara toplam, INDIRIM10 eşiği | < 200 / ≥ 200 | 199,99, 200,00 | 199,99, 200,00 | 199,98, 199,99, 200,00, 200,01 |
| Ara toplam, 50TL eşiği | < 300 / ≥ 300 | 299,99, 300,00 | 299,99, 300,00 | 299,98, 299,99, 300,00, 300,01 |
| Ara toplam, kargo eşiği (kuponsuz) | < 500 / ≥ 500 | 499,99, 500,00 | 499,99, 500,00 | 499,98, 499,99, 500,00, 500,01 |
| Ara toplam, kargo eşiği (INDIRIM10 ile) | < 500 / ≥ 500 | 499,99, 500,00 | 499,99, 500,00 | 499,98, 499,99, 500,00, 500,01 |

Notlar:
- Birim fiyatın üst sınırı gereksinimde yoktur (bkz. B4); bu yüzden yalnızca alt sınır analiz edilir.
- Kargo eşiği iki kez analiz edilmiştir. Kuponsuz satır G4'ün kendisini, INDIRIM10'lu satır ise "kargo indirimden önceki ara toplama göre belirlenir" kuralını sınırda dener: ara toplam 500,00 iken %10 indirimle tutar 450'ye düşer ama kargo yine 0 olmalıdır. Kargo yanlışlıkla indirim sonrası tutara göre hesaplanırsa bu sınırda ortaya çıkar.
- Ara toplam sınırlarında tek ürün kullanıldı (`[(X, 1)]`), böylece ara toplam doğrudan X olur ve başka bir kural sonucu etkilemez.

### 2.2.2 Test durumları

2 değerli sütunu "E" olan satırlar 2 değerli BVA kümesindedir; 3 değerli BVA kümesi bütün satırları kapsar.

Sepet uzunluğu (kupon `None`):

| TD | TK | Ön koşul | Değer | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-08 | TK-01 | Ö1 | 0 | `[]` | E | VE (2.1 ile ortak) |
| TD-23 | TK-01, TK-07 | Ö1 | 1 | `[(10.0, 1)]` | E | 49.90 |
| TD-24 | TK-01, TK-08 | Ö1 | 2 | `[(10.0, 1), (20.0, 1)]` | H | 69.90 |

Birim fiyat (adet 1, kupon `None`):

| TD | TK | Ön koşul | Değer | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-25 | TK-03 | Ö1 | −0,01 | `[(-0.01, 1)]` | H | VE |
| TD-26 | TK-03 | Ö1 | 0 | `[(0.0, 1)]` | E | VE |
| TD-27 | TK-03 | Ö1 | 0,01 | `[(0.01, 1)]` | E | 39.91 |
| TD-28 | TK-03 | Ö1 | 0,02 | `[(0.02, 1)]` | H | 39.92 |

Adet (birim fiyat 1.0, kupon `None`; fiyat 1 seçildi ki adet 99'da bile ara toplam 500 eşiğine ulaşmasın ve kargo kuralı karışmasın):

| TD | TK | Ön koşul | Değer | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-29 | TK-05 | Ö1 | −1 | `[(1.0, -1)]` | H | VE |
| TD-30 | TK-05 | Ö1 | 0 | `[(1.0, 0)]` | E | VE |
| TD-31 | TK-05 | Ö1 | 1 | `[(1.0, 1)]` | E | 40.90 |
| TD-32 | TK-05 | Ö1 | 2 | `[(1.0, 2)]` | H | 41.90 |
| TD-33 | TK-05 | Ö1 | 98 | `[(1.0, 98)]` | H | 137.90 |
| TD-34 | TK-05 | Ö1 | 99 | `[(1.0, 99)]` | E | 138.90 |
| TD-35 | TK-05 | Ö1 | 100 | `[(1.0, 100)]` | E | VE |
| TD-36 | TK-05 | Ö1 | 101 | `[(1.0, 101)]` | H | VE |

Ara toplam, KARGOBEDAVA eşiği 100 (kupon `"KARGOBEDAVA"`):

| TD | TK | Ön koşul | Ara toplam | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-37 | TK-11 | Ö1 | 99,98 | `[(99.98, 1)]` | H | 139.88 (kupon yok sayılır, kargo 39,90) |
| TD-38 | TK-11 | Ö1 | 99,99 | `[(99.99, 1)]` | E | 139.89 |
| TD-39 | TK-11 | Ö1 | 100,00 | `[(100.00, 1)]` | E | 100.00 (kargo 0) |
| TD-40 | TK-11 | Ö1 | 100,01 | `[(100.01, 1)]` | H | 100.01 |

Ara toplam, INDIRIM10 eşiği 200 (kupon `"INDIRIM10"`):

| TD | TK | Ön koşul | Ara toplam | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-41 | TK-09 | Ö1 | 199,98 | `[(199.98, 1)]` | H | 239.88 (kupon yok sayılır) |
| TD-42 | TK-09 | Ö1 | 199,99 | `[(199.99, 1)]` | E | 239.89 |
| TD-43 | TK-09 | Ö1 | 200,00 | `[(200.00, 1)]` | E | 219.90 (200 − 20 + 39,90) |
| TD-44 | TK-09, TK-18 | Ö1 | 200,01 | `[(200.01, 1)]` | H | 219.91 (219,909 yuvarlanır) |

Ara toplam, 50TL eşiği 300 (kupon `"50TL"`):

| TD | TK | Ön koşul | Ara toplam | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-45 | TK-10 | Ö1 | 299,98 | `[(299.98, 1)]` | H | 339.88 (kupon yok sayılır) |
| TD-46 | TK-10 | Ö1 | 299,99 | `[(299.99, 1)]` | E | 339.89 |
| TD-47 | TK-10 | Ö1 | 300,00 | `[(300.00, 1)]` | E | 289.90 (300 − 50 + 39,90) |
| TD-48 | TK-10 | Ö1 | 300,01 | `[(300.01, 1)]` | H | 289.91 |

Ara toplam, kargo eşiği 500, kuponsuz (kupon `None`):

| TD | TK | Ön koşul | Ara toplam | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-49 | TK-15 | Ö1 | 499,98 | `[(499.98, 1)]` | H | 539.88 |
| TD-50 | TK-15 | Ö1 | 499,99 | `[(499.99, 1)]` | E | 539.89 |
| TD-51 | TK-15 | Ö1 | 500,00 | `[(500.00, 1)]` | E | 500.00 (kargo 0) |
| TD-52 | TK-15 | Ö1 | 500,01 | `[(500.01, 1)]` | H | 500.01 |

Ara toplam, kargo eşiği 500, INDIRIM10 ile (kupon `"INDIRIM10"`):

| TD | TK | Ön koşul | Ara toplam | Girdi | 2 değerli | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-53 | TK-16 | Ö1 | 499,98 | `[(499.98, 1)]` | H | 489.88 (499,98 − 49,998 + 39,90) |
| TD-54 | TK-16 | Ö1 | 499,99 | `[(499.99, 1)]` | E | 489.89 |
| TD-55 | TK-16 | Ö1 | 500,00 | `[(500.00, 1)]` | E | 450.00 (500 − 50 + 0) |
| TD-56 | TK-16, TK-18 | Ö1 | 500,01 | `[(500.01, 1)]` | H | 450.01 (450,009 yuvarlanır) |

### 2.2.3 2 değerli ve 3 değerli BVA farkı (örnek)

2 değerli BVA her sınırda sınırın iki yanından birer değer dener; 3 değerli BVA buna sınır değerin öbür komşusunu da ekler. Fark, sınır koşulu yanlış bir karşılaştırmayla yazıldığında ortaya çıkar.

Örnek, adet üst sınırı: Doğru kural "1 ≤ adet ≤ 99". Kodda bu kontrolün yanlışlıkla `adet == 100 ise hata ver` şeklinde yazıldığını düşünelim.

| Değer | Doğru davranış | Hatalı kodun davranışı | 2 değerli BVA dener mi? | 3 değerli BVA dener mi? |
|---|---|---|---|---|
| 98 | kabul | kabul | Hayır | Evet |
| 99 | kabul | kabul | Evet | Evet |
| 100 | VE | VE | Evet | Evet |
| 101 | VE | kabul (hata) | Hayır | Evet |

2 değerli BVA'daki iki test de (99 ve 100) geçer, hata görünmez. 3 değerli BVA'nın eklediği 101 değeri hatayı yakalar. Aynı mantık ara toplam eşiklerinde de geçerlidir: eşik `ara == 200` gibi yalnızca tek noktayı kontrol eden bir koşulla yazılırsa 2 değerli BVA (199,99 ve 200,00) hatayı kaçırır, 3 değerli BVA'nın 200,01 değeri yakalar.

Bedeli: Bu tasarımda 2 değerli BVA 18 değer, 3 değerli BVA 35 değer gerektirir. Yani 3 değerli BVA neredeyse iki kat test ister. Riskin yüksek olduğu eşiklerde (kupon ve kargo, bkz. risk analizi) bu ek maliyet kabul edildi.

### 2.2.4 Sınır değer kapsama oranı

BVA kapsama oranı = test edilen sınır değer sayısı / belirlenen sınır değer sayısı

| Girdi | 2 değerli (belirlenen / test edilen) | 3 değerli (belirlenen / test edilen) |
|---|---|---|
| Sepet uzunluğu | 2 / 2 | 3 / 3 |
| Birim fiyat | 2 / 2 | 4 / 4 |
| Adet | 4 / 4 | 8 / 8 |
| Ara toplam, 100 | 2 / 2 | 4 / 4 |
| Ara toplam, 200 | 2 / 2 | 4 / 4 |
| Ara toplam, 300 | 2 / 2 | 4 / 4 |
| Ara toplam, 500 (kuponsuz) | 2 / 2 | 4 / 4 |
| Ara toplam, 500 (INDIRIM10) | 2 / 2 | 4 / 4 |
| Toplam | 18 / 18 = %100 | 35 / 35 = %100 |

---

## 2.3 Karar tablosu 1 — Kupon ve indirim kuralları

Kaynak: G3 (kupon kuralları), G5 (genel toplam).

### Koşullar

| Kod | Koşul | Değerler |
|---|---|---|
| C1 | Kupon | Yok (`None`), INDIRIM10, 50TL, KARGOBEDAVA, Geçersiz (listede olmayan) |
| C2 | Ara toplam aralığı | < 100, 100–199,99, 200–299,99, ≥ 300 |

C1 genişletilmiş girdili (beş değerli) bir koşuldur. Neden: Sepete aynı anda tek bir kupon girilebilir; kuponları beş ayrı evet/hayır koşulu yapmak, birden fazla kuponun aynı anda "evet" olduğu çok sayıda olanaksız sütun üretirdi. C2'nin aralıkları kuponların minimum tutarlarından (100, 200, 300) gelir.

### Eylemler

| Kod | Eylem |
|---|---|
| E1 | `ValueError` fırlatılır |
| E2 | Ara toplamdan %10 indirim yapılır |
| E3 | Ara toplamdan 50 TL indirim yapılır |
| E4 | Kargo ücretsiz olur (kupon nedeniyle) |
| E5 | Kupon etkisizdir: indirim 0, kargo G4'e göre (kupon yok ya da minimum tutar sağlanmadığı için yok sayılır) |

### Tam tablo

Tam tablo 5 × 4 = 20 sütundan oluşur. PDF genişliğine sığması için sütunlar aşağıda satır olarak yazılmıştır (her satır bir kural/sütundur).

| Sütun | C1 Kupon | C2 Ara toplam | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|---|---|
| 1 | Yok | < 100 | | | | | X |
| 2 | Yok | 100–199,99 | | | | | X |
| 3 | Yok | 200–299,99 | | | | | X |
| 4 | Yok | ≥ 300 | | | | | X |
| 5 | INDIRIM10 | < 100 | | | | | X |
| 6 | INDIRIM10 | 100–199,99 | | | | | X |
| 7 | INDIRIM10 | 200–299,99 | | X | | | |
| 8 | INDIRIM10 | ≥ 300 | | X | | | |
| 9 | 50TL | < 100 | | | | | X |
| 10 | 50TL | 100–199,99 | | | | | X |
| 11 | 50TL | 200–299,99 | | | | | X |
| 12 | 50TL | ≥ 300 | | | X | | |
| 13 | KARGOBEDAVA | < 100 | | | | | X |
| 14 | KARGOBEDAVA | 100–199,99 | | | | X | |
| 15 | KARGOBEDAVA | 200–299,99 | | | | X | |
| 16 | KARGOBEDAVA | ≥ 300 | | | | X | |
| 17 | Geçersiz | < 100 | X | | | | |
| 18 | Geçersiz | 100–199,99 | X | | | | |
| 19 | Geçersiz | 200–299,99 | X | | | | |
| 20 | Geçersiz | ≥ 300 | X | | | | |

### Sadeleştirilmiş tablo

| | KT1-K1 | KT1-K2 | KT1-K3 | KT1-K4 | KT1-K5 | KT1-K6 | KT1-K7 | KT1-K8 |
|---|---|---|---|---|---|---|---|---|
| C1 Kupon | Yok | Geçersiz | INDIRIM10 | INDIRIM10 | 50TL | 50TL | KARGOBEDAVA | KARGOBEDAVA |
| C2 Ara toplam | – | – | < 200 | ≥ 200 | < 300 | ≥ 300 | < 100 | ≥ 100 |
| E1 ValueError | | X | | | | | | |
| E2 %10 indirim | | | | X | | | | |
| E3 50 TL indirim | | | | | | X | | |
| E4 Kargo ücretsiz | | | | | | | | X |
| E5 Kupon etkisiz | X | | X | | X | | X | |
| Birleşen tam tablo sütunları | 1–4 | 17–20 | 5, 6 | 7, 8 | 9–11 | 12 | 13 | 14–16 |

"–" o koşulun sonucu etkilemediğini (önemsiz koşul) gösterir.

### Hangi sütunlar neden birleştirildi?

- 1–4 → KT1-K1: Kupon yoksa ara toplam hangi aralıkta olursa olsun indirim yapılmaz. C2 bu kural grubunda sonucu etkilemez (kargo üzerindeki etkisi Karar tablosu 2'nin konusudur).
- 17–20 → KT1-K2: Listede olmayan kupon tutar ne olursa olsun `ValueError` fırlatır (G3). Hata, minimum tutar kontrolünden bağımsızdır.
- 5, 6 → KT1-K3: İkisinde de ara toplam INDIRIM10'un 200 TL minimumunun altındadır; kupon yok sayılır.
- 7, 8 → KT1-K4: 200 ve üzerindeki her tutarda aynı %10 indirim uygulanır; 300 eşiği INDIRIM10 için anlamsızdır.
- 9–11 → KT1-K5: Üçünde de ara toplam 50TL'nin 300 TL minimumunun altındadır; kupon yok sayılır.
- 12 → KT1-K6: Birleştirilecek komşu sütun yoktur, tek başına kalır.
- 13 → KT1-K7: KARGOBEDAVA'nın 100 TL minimumunun altında kalan tek aralıktır.
- 14–16 → KT1-K8: 100 ve üzerindeki her tutarda kargo ücretsizdir; 200 ve 300 eşikleri KARGOBEDAVA için anlamsızdır.

Sonuç: 20 sütun 8 kurala indi. Birleştirilen sütunlardaki eşik geçişleri (ör. INDIRIM10'da 199,99 → 200,00) 2.2'de BVA ile ayrıca test edildiği için birleştirme sınırları test dışı bırakmaz.

### Test durumları

KT1 testlerinde ara toplam 500'ün altında seçilmiştir; böylece kargo her zaman G4'e göre 39,90 TL'dir (kupon KARGOBEDAVA değilse) ve sonucu yalnızca kupon kuralı belirler.

| TD | Kural | TK | Ön koşul | Girdi (`urunler`, `kupon`) | Beklenen sonuç |
|---|---|---|---|---|---|
| TD-57 | KT1-K1 | TK-08, TK-14 | Ö1 | `[(60.0, 2), (30.0, 1)]`, `None` | 189.90 (ara 150 + 39,90) |
| TD-58 | KT1-K2 | TK-12 | Ö1 | `[(350.0, 1)]`, `"YILBASI"` | VE (ara 350 olmasına rağmen) |
| TD-59 | KT1-K3 | TK-09 | Ö1 | `[(150.0, 1)]`, `"INDIRIM10"` | 189.90 (kupon yok sayılır) |
| TD-60 | KT1-K4 | TK-08, TK-09 | Ö1 | `[(120.0, 2), (10.0, 3)]`, `"INDIRIM10"` | 282.90 (ara 270 − 27 + 39,90) |
| TD-61 | KT1-K5 | TK-10 | Ö1 | `[(250.0, 1)]`, `"50TL"` | 289.90 (kupon yok sayılır) |
| TD-62 | KT1-K6 | TK-10 | Ö1 | `[(200.0, 2)]`, `"50TL"` | 389.90 (ara 400 − 50 + 39,90) |
| TD-63 | KT1-K7 | TK-11 | Ö1 | `[(80.0, 1)]`, `"KARGOBEDAVA"` | 119.90 (kupon yok sayılır) |
| TD-64 | KT1-K8 | TK-11 | Ö1 | `[(75.0, 2)]`, `"KARGOBEDAVA"` | 150.00 (kargo 0) |

Karar tablosu 1 kapsaması = test edilen kural / toplam kural = 8 / 8 = %100.

---

## 2.4 Karar tablosu 2 — Kargo kuralları

Kaynak: G4 (kargo eşiği ve indirim öncesi ara toplam), G3 (KARGOBEDAVA kuponu).

### Koşullar

| Kod | Koşul | Değerler |
|---|---|---|
| C1 | İndirimden önceki ara toplam ≥ 500 mü? | E / H |
| C2 | Kupon türü | Yok, İndirim kuponu (INDIRIM10 veya 50TL), KARGOBEDAVA |
| C3 | Ara toplam ≥ 100 mü? (KARGOBEDAVA minimumu) | E / H |

C2'de INDIRIM10 ve 50TL tek bir "İndirim kuponu" değeri altında toplandı. Neden: Bu tablonun konusu kargodur ve iki kupon da kargoya doğrudan dokunmaz; ancak ara toplamı düşürdükleri için kargonun yanlışlıkla indirim sonrası tutara göre hesaplanması riski taşırlar (G4). Geçersiz kupon bu tabloya alınmadı, çünkü hesaplama yapılmadan `ValueError` fırlatılır (Karar tablosu 1, KT1-K2).

### Eylemler

| Kod | Eylem |
|---|---|
| E1 | Kargo 0 TL |
| E2 | Kargo 39,90 TL |

### Tam tablo

3 koşulun değer sayılarının çarpımı 2 × 3 × 2 = 12 sütundur.

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 | S11 | S12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 Ara ≥ 500 | E | E | E | E | E | E | H | H | H | H | H | H |
| C2 Kupon | Yok | Yok | İnd. | İnd. | KB | KB | Yok | Yok | İnd. | İnd. | KB | KB |
| C3 Ara ≥ 100 | E | H | E | H | E | H | E | H | E | H | E | H |
| E1 Kargo 0 | X | | X | | X | | | | | | X | |
| E2 Kargo 39,90 | | | | | | | X | X | X | X | | X |
| Not | | olanaksız | | olanaksız | | olanaksız | | | | | | |

İnd. = İndirim kuponu (INDIRIM10 veya 50TL), KB = KARGOBEDAVA.

S2, S4 ve S6 olanaksızdır: ara toplam 500 veya üzerindeyse 100'den de büyüktür, yani C1 = E iken C3 = H olamaz. Geriye 9 uygulanabilir sütun kalır.

### Sadeleştirilmiş tablo

| | KT2-K1 | KT2-K2 | KT2-K3 | KT2-K4 |
|---|---|---|---|---|
| C1 Ara ≥ 500 | E | H | H | H |
| C2 Kupon | – | Yok veya İnd. | KB | KB |
| C3 Ara ≥ 100 | – | – | E | H |
| E1 Kargo 0 | X | | X | |
| E2 Kargo 39,90 | | X | | X |
| Birleşen tam tablo sütunları | S1, S3, S5 | S7, S8, S9, S10 | S11 | S12 |

### Hangi sütunlar neden birleştirildi?

- S1, S3, S5 → KT2-K1: İndirim öncesi ara toplam 500 veya üzerindeyse kargo 0'dır (G4); kuponun ne olduğu sonucu değiştirmez. Bu birleştirmenin önemli noktası S3'tür: indirim kuponu tutarı 500'ün altına düşürse bile kargo 0 kalır, çünkü G4 kargoyu indirimden önceki ara toplama bağlar. C3 de önemsizdir, çünkü C1 = E iken C3 zaten E'dir.
- S7, S8, S9, S10 → KT2-K2: Kupon KARGOBEDAVA değilken ve ara toplam 500'ün altındayken kargo her durumda 39,90 TL'dir. Kuponun olmaması veya bir indirim kuponu olması kargoyu değiştirmez; ara toplamın 100'ün üstünde ya da altında olması da önemsizdir, çünkü 100 eşiği yalnızca KARGOBEDAVA için anlamlıdır.
- S11 → KT2-K3: KARGOBEDAVA minimumu sağlandığı için kargo 0'dır; birleşecek eşi yoktur.
- S12 → KT2-K4: KARGOBEDAVA minimumu sağlanmadığı için kupon yok sayılır, kargo 39,90 TL'dir.
- S2, S4, S6: Olanaksız olduğu için tablodan çıkarıldı.

Sonuç: 12 sütun, 3 olanaksız sütun atıldıktan ve 6 sütun birleştirildikten sonra 4 kurala indi.

### Test durumları

Sadeleştirilmiş tablo en az 4 test gerektirir. Ancak "kargo indirim öncesi ara toplama göre" kuralı (G4) yüksek riskli olduğu için birleştirilen sütunların her biri ayrıca test edildi: 9 uygulanabilir sütunun tamamı, indirim kuponu içeren sütunlarda (S3, S9) iki kuponun her biri için birer test durumu. Neden: Birleştirme "bu sütunların sonucu aynı olmalı" varsayımına dayanır; hatalı kod tam da bu varsayımı bozar (ör. kargoyu indirim sonrası tutara göre hesaplar).

| TD | Kural | Sütun | TK | Ön koşul | Girdi (`urunler`, `kupon`) | Beklenen sonuç |
|---|---|---|---|---|---|---|
| TD-65 | KT2-K1 | S1 | TK-15 | Ö1 | `[(300.0, 2)]`, `None` | 600.00 (ara 600, kargo 0) |
| TD-66 | KT2-K1 | S3 | TK-16 | Ö1 | `[(250.0, 2)]`, `"INDIRIM10"` | 450.00 (ara 500 − 50, kargo 0) |
| TD-67 | KT2-K1 | S3 | TK-16 | Ö1 | `[(260.0, 2)]`, `"50TL"` | 470.00 (ara 520 − 50, kargo 0) |
| TD-68 | KT2-K1 | S5 | TK-11, TK-15 | Ö1 | `[(550.0, 1)]`, `"KARGOBEDAVA"` | 550.00 (kargo zaten 0, hata yok) |
| TD-69 | KT2-K2 | S7 | TK-15 | Ö1 | `[(150.0, 2)]`, `None` | 339.90 (ara 300 + 39,90) |
| TD-70 | KT2-K2 | S8 | TK-15 | Ö1 | `[(45.0, 2)]`, `None` | 129.90 (ara 90 + 39,90) |
| TD-71 | KT2-K2 | S9 | TK-16 | Ö1 | `[(120.0, 4)]`, `"INDIRIM10"` | 471.90 (ara 480 − 48 + 39,90) |
| TD-72 | KT2-K2 | S9 | TK-16 | Ö1 | `[(160.0, 3)]`, `"50TL"` | 469.90 (ara 480 − 50 + 39,90) |
| TD-73 | KT2-K2 | S10 | TK-09, TK-15 | Ö1 | `[(30.0, 3)]`, `"INDIRIM10"` | 129.90 (kupon yok sayılır) |
| TD-74 | KT2-K3 | S11 | TK-11 | Ö1 | `[(120.0, 2)]`, `"KARGOBEDAVA"` | 240.00 (kargo 0) |
| TD-75 | KT2-K4 | S12 | TK-11 | Ö1 | `[(30.0, 3)]`, `"KARGOBEDAVA"` | 129.90 (kupon yok sayılır) |

Karar tablosu 2 kapsaması:
- Sadeleştirilmiş kurallar: 4 / 4 = %100
- Tam tablodaki uygulanabilir sütunlar: 9 / 9 = %100

---

## 2.5 Kapsama özeti

| Teknik | Ölçüt | Sonuç |
|---|---|---|
| Denklik payları | Kapsanan pay / toplam pay | 29 / 29 = %100 |
| 2 değerli BVA | Test edilen sınır değer / belirlenen | 18 / 18 = %100 |
| 3 değerli BVA | Test edilen sınır değer / belirlenen | 35 / 35 = %100 |
| Karar tablosu 1 | Test edilen kural / toplam kural | 8 / 8 = %100 |
| Karar tablosu 2 | Test edilen kural / toplam kural | 4 / 4 = %100 (uygulanabilir sütun 9 / 9) |

Toplam 75 test durumu (TD-01 – TD-75) tasarlandı: 22'si denklik payı, 34'ü sınır değer (TD-08 denklik payı ile ortak), 8'i karar tablosu 1, 11'i karar tablosu 2. Bu test durumları beyaz kutu sorumlusu tarafından `tests/test_sepet.py` içinde pytest testi olarak kodlanacaktır (#8); her testin docstring'inde TD numarası ve ilgili gereksinim (Gx) yazılır.

%100 kara kutu kapsaması, sistemde hata kalmadığı anlamına gelmez; yalnızca seçilen modeldeki (paylar, sınırlar, kurallar) her öğenin en az bir kez denendiğini gösterir. Modelde olmayan durumlar (ör. B2'deki `2.0` adet, `True` gibi mantıksal değerler, çok büyük fiyatlar) keşif testi ve hata tahminine bırakılmıştır (Bileşen 4).
