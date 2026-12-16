# 4. Keşif testi

> Issue: #10 · Sorumlu: test yöneticisi

## 4.1 Şartname (charter)

Şartname cümlesi: Sepet ve kupon hesaplamasını, kara kutu modelinin dışında kalan girdilerle (kupon yazımı ve türü, `NaN`/sonsuz fiyat, `2.0` ve `True` adet, yapısı bozuk ürün/sepet, çok satırlı ondalık toplamlar) ve kupon ile 500 TL kargo eşiğinin birlikte kullanıldığı sepetlerle keşfet; gereksinime aykırı kabul, yanlış hata türü ve eşik çevresindeki hesaplama hatalarını bulmak için.

| Alan | İçerik |
|---|---|
| Hedef (Keşfet …) | `sepet_toplami(urunler, kupon=None)` fonksiyonu; özellikle kupon girişi, girdi doğrulama uçları, kupon ve kargo eşiklerinin etkileşimi ve ondalık toplamlar. |
| Kaynaklar (… ile) | Python 3 etkileşimli çağrılar (kökten `python3 -c` ve küçük betikler, bkz. `kanitlar/kesif_betik_1.py`, `kesif_betik_2.py`); hata tahmini; kara kutu modelinde olmayan girdi türleri (B2, B8, B9 ve B12–B22 varsayımları); eşik komşuları ve kayan nokta bilinen tuzakları (0,1 + 0,2, 33,3 × 3). |
| Amaç (… bulmak için) | G0'a aykırı kabul veya yanlış istisna türü; G3 harf duyarlılığı ve eşik ihlalleri; G4 kargonun indirimden önceki ara toplama göre belirlenmemesi; G5 sonucun anlamsız (`NaN`, `inf`) olması; kara kutu modelinin göremediği hatalar. |
| Süre | 35 dk (2026-12-01, 18:10 – 18:45) |
| Oturumu yürüten | Leyla (@lilahoshi) |
| Notlar | Bkz. 4.2 (oturum notları) ve 4.3 (hata tahmini tablosu). Ham terminal çıktısı: `kanitlar/kesif_oturumu.txt`. |
| Bulgular | Bkz. 4.4. Gereksinime aykırı gözlemler H-01 – H-09 olarak 07'de raporlanmıştır. Açık sorular 4.4'te ayrıca listelenmiştir. |
| Sonraki oturum için fikirler | Bkz. 4.5. |

## 4.2 Oturum notları

Yöntem notu: Aşağıdaki denemeler `kanitlar/kesif_betik_1.py` ve `kanitlar/kesif_betik_2.py` betikleriyle çalıştırılmıştır; ham çıktı `kanitlar/kesif_oturumu.txt` dosyasındadır (proje kökünden `python3 kanitlar/kesif_betik_1.py` ve `kesif_betik_2.py`). Zamanlanmış oturum Leyla (@lilahoshi) tarafından yürütülmüş ve tüm komutlar proje kökünden `sistemler/sepet.py` üzerinde doğrulanmıştır.

Notlar sırasıyla tutulmuştur. Her giriş, ham çıktıda aynı kimlikle bulunur; keşif etiketleri `E-` ile başlar (örn. E-A3), böylece B1–B22 varsayım kimlikleriyle karışmaz. Beklenen sonuçlar gereksinimden (G1–G5) ve 1.2'deki varsayımlardan alınmıştır.

Adım 1 – Hedef: kara kutu modelinin (02) kapsamadığı girdiler. Plan: A kupon biçimi, B fiyat, C adet, D ürün/sepet yapısı, E kayan nokta, F çok satırlı sepet, G kupon ve 500 eşiği, K ikinci tur yoklamalar.

Adım 2 – A: kupon yazımı. `" INDIRIM10 "` ile 150 TL sepet [E-A1] 189.9 döndürdü; hata verilmedi, `ValueError` beklenirdi (B12). 250 TL ile tekrarlandığında [E-K1] 264.9 çıktı (kuponsuz 289.9, [E-K2]); yani boşluklu kupon kabul edilmiş ve %10 indirim uygulanmıştır. `"\tINDIRIM10\n"` 200 TL ile [E-A7] 239.9, 250 TL ile [E-A16] 264.9 verdi: indirim uygulandı. Bu gözlem H-08 olarak değerlendirilmiştir (gereksinim kupon adlarını listedeki yazımıyla tanımlıyor, boşluk için sessiz).

Adım 3 – A: harf büyüklüğü. `"indirim10"` ile 250 TL [E-K3]: 264.9, indirim uygulandı. `"Indirim10"` 200 TL ile [E-A4] hata vermedi (239.9); 250 TL ile [E-A17] 264.9: indirim uygulandı. `"50tl"` ile 300 TL [E-A5] 289.9 (50 TL indirim uygulandı), `"kargobedava"` ile 120 TL [E-A6] 120.0 (kargo ücretsiz). G3 ve B1/TD-20 gereği hepsinde `ValueError` beklenirdi. Ek durum: `"ındirim10"` (Türkçe noktasız ı) 200 TL ile [E-A14] hata vermedi, 250 TL ile [E-A18] 264.9: indirim uygulandı. Unicode büyük harfe çevirme `ı` karakterini `I` yapıyor gibi görünüyor; farklı bir yazım `INDIRIM10` olarak işleniyor. `"INDİRİM10"` (noktalı İ) [E-A13] ve tam genişlikli `"50ＴＬ"` [E-A15] ise `ValueError` verdi. Not: Bu denemelerin bir kısmı kara kutudaki TD-20 ile aynı hata sınıfındadır.

Adım 4 – A: kupon türü. `10` [E-A9] `AttributeError: 'int' object has no attribute 'strip'` ile sonuçlandı; `["50TL"]` [E-A11] ve `False` [E-A12] aynı hatayı verdi. Beklenen `ValueError` (G0, B9). `b"50TL"` [E-A10], `b"INDIRIM10"` [E-K17] ve `b""` [E-K18] `ValueError` verdi; bayt dizisi için sonuç doğrudur. `"   "` (yalnız boşluk) [E-A8] `ValueError` verdi, uygun.

Adım 5 – B: fiyat. `NaN` fiyat [E-B1] `nan` döndürdü, hata verilmedi; `ValueError` beklenirdi (NaN > 0 değil). `inf` [E-B2] `inf` döndürdü; `inf` ve INDIRIM10 birlikte [E-B4] `nan`. `-inf` [E-B3] `ValueError`, uygun. Fiyat `0.0` ve `-0.0` [E-B7, E-B8] kabul edildi: `[(0.0, 1)]` → 39.9 (yalnız kargo). G1c "fiyat > 0" gereği `ValueError` beklenirdi (TD-26). Hata iletisi "Birim fiyat 0'dan büyük olmalıdır" olduğu hâlde 0 kabul ediliyor (ileti ile davranış tutarsız). `[(0.0, 1), (100.0, 1)]` [E-B9] → 139.9 (0 fiyatlı satır sessizce geçti). `True` fiyat [E-B10], `Decimal` [E-B11], `complex` [E-B12], `None` [E-B17] hepsi `ValueError`, uygun (B17 ve B22 varsayımları: sayı = `int` veya `float`, `bool`, `Decimal` ve `complex` geçersiz). 1e-9 fiyat [E-B13] 39.9 döndürdü (0'dan büyük, geçerli, uygun).

Adım 6 – B: çok büyük değerler. `1e308 × 99` [E-B14] `inf` döndürdü. İki satır (1e308 × 99) kuponsuz [E-B18] `inf`, INDIRIM10 ile [E-B15] `nan` (inf − inf). `10**30` tamsayı fiyat [E-B16] sonucu `1000000000000000000000000000000` (tip `int`). B21 varsayımına göre sonlu olmayan sonuç beklenmez; pratik bir durum olmadığı için gözlem olarak not edilmiştir.

Adım 7 – C: adet. `2.0` [E-C1], `True` [E-C2] ve `False` [E-C3] `ValueError` verdi: B17 varsayımıyla uyumlu. `None` [E-C9] ve `NaN` [E-C10] `ValueError`. Adet 1 [E-C5] ve 99 [E-C6] kabul (uygun), 100 [E-C7] ve `10**20` [E-C8] `ValueError` (uygun). Adet 0 [E-C4]: `[(50.0, 0)]` → 39.9, kabul edildi; G1d gereği `ValueError` beklenirdi (TD-30). `[(50.0, 2), (50.0, 0)]` [E-D13] → 139.9 (0 adetli satır sessizce toplamdan düştü).

Adım 8 – D: yapı. Ürün olarak liste `[50.0, 2]` [E-D1], 3 elemanlı tuple [E-D2], 1 elemanlı [E-D3], boş tuple [E-D4], `None` [E-D10], sözlük [E-D11]: hepsi `ValueError` (B18, uygun). Tuple sepet `((50.0, 2),)` [E-D5] `ValueError` verdi, ancak ileti "Sepet boş olamaz": sepet boş değil, liste değil; ileti yanıltıcıdır. Aynı ileti üreteç [E-D6], sözlük [E-D7], metin [E-D8] ve `None` [E-D9] için de verildi. `namedtuple` ürün [E-D12, E-D14] kabul edildi: 139.9; B18'e göre uygun (tuple alt sınıfı).

Adım 9 – E: kayan nokta. `[(0.1, 3)]` [E-E1] 40.2; `[(0.1, 1), (0.2, 1)]` [E-E2] 40.2, uygun (39,90 + 0,30). 100 satır × 0,1 [E-E3] 49.9 (10,00 + 39,90), uygun. Yarım kuruş durumları: 0.005 → 39.91 [E-E4] (ara+kargo 39,905); 1.005 → 40.91 [E-E5] (40,905); 2.675 → 42.57 [E-E6] (42,575, aşağı); 10.125 → 50.02 [E-E7] (50,025, aşağı); 10.135 → 50.03 [E-E8] (50,035, aşağı). Yön tutarsız görünüyor (E-E4 yukarı, E-E6 – E-E8 aşağı). Yarım kuruş kuralı gereksinimde yazılı olmadığı için (B11) bunlar ihlal olarak değil, açık soru olarak kaydedilmiştir. 33,3 × 3 [E-E12] 139.8 (gerçek toplam 99,9 < 100, kargo ücretsiz değil; doğru). 19,99 × 10 = 199,9 [E-E18]: 239.8 (INDIRIM10 yok sayılır, doğru). 29,99 × 10 = 299,9 [E-E19]: 339.8 (50TL yok sayılır, doğru).

Adım 10 – F ve K: çok satırlı sepet ve eşikler. 500 satır × 1,0 [E-F1] 500.0 ve 499 satır [E-F2] 538.9: ara toplam 500 → kargo 0, 499 → kargo 39,90; uygun. 5 satır × 100 [E-F3] ve 10 × 50 [E-F4] 500.0, uygun. 5000 × 0,1 [E-F5] 500.0, uygun. 100000 satır [E-F8] sorunsuz çalıştı. Ondalık birikim: 1000 satır × 0,10 TL, gerçek toplam 100,00 TL; KARGOBEDAVA ile [E-K4] 139.9 döndü, beklenen 100.00 (ara toplam 100,00 ≥ 100, kargo ücretsiz). `sum([0.1]*1000)` bilgisayarda 99.9999999999986 verdiği için eşik karşılaştırması `< 100` sonucuna düşmüştür [E-K0]. 3000 × 0,10 (gerçek 300,00) ile `50TL` [E-K6] 339.9, beklenen 289.90. B20 varsayımına göre aykırıdır. Tek satırlı kontrol: `[(100.0, 1)]` + KARGOBEDAVA [E-K5] 100.0 doğru; sorun satır sayısıyla ilgili birikimden geliyor.

Adım 11 – G: kupon ve 500 eşiği. `[(500.0, 1)]` + INDIRIM10 [E-G1]: 489.9; beklenen 450.00 (ara toplam 500 ≥ 500 → kargo 0; 500 − 50 = 450). Gözlenen 489.9 = 450 + 39,90, yani kargo indirimli tutarla (450 < 500) belirlenmiş görünüyor. `[(550.0, 1)]` + INDIRIM10 [E-G4]: 534.9; beklenen 495.00. `[(520.0, 1)]` + INDIRIM10 [E-K12]: 507.9; beklenen 468.00. `[(500.0, 1)]` + `50TL` [E-G7]: 489.9; beklenen 450.00. `[(520.0, 1)]` + `50TL` [E-G8]: 509.9; beklenen 470.00. `[(549.99, 1)]` + `50TL` [E-G9]: 539.89; beklenen 499.99. `[(555.55, 1)]` + INDIRIM10 [E-G2]: 539.89; beklenen yaklaşık 500.00 (555,55 − 55,555 = 499,995, kargo 0). Kuponsuz kontrol `[(500.0, 1)]` [E-G11]: 500.0 doğru. Tam eşik denemeleri: `50TL` 300,00 [E-G13] 289.9 doğru, 299,99 [E-G14] 339.89 doğru; KARGOBEDAVA 100,00 [E-G18] 100.0 doğru, 99,99 [E-G19] 139.89 doğru. `INDIRIM10` 200,01 [E-G16] 219.91 doğru, 199,99 [E-G17] 239.89 doğru; tam 200,00 [E-G15, E-K13] ise 239.9: indirim yok, beklenen 219.90 (TD-43). Eşik kuralı bu kupon için "daha büyük" gibi davranıyor.

Adım 12 – Kapanış. Girdi listesinin işlem sonunda değişmediği doğrulandı [E-J1]. Argümansız veya fazla argümanlı çağrılar `TypeError` verir [E-I2, E-I3]; bu kapsam dışıdır, gözlem olarak not edilmiştir.

## 4.3 Hata tahmini (error guessing) ile denenen girdiler

Sonuç sütunu gerçek çıktıyı ve gereksinime (G0–G5, 1.2 varsayımları) uygunluğu gösterir. "Aykırı" olanlar 4.4'te H-0x kimlikleriyle ele alınmıştır.

| Girdi (`urunler`, `kupon`) | Neden denendi | Sonuç |
|---|---|---|
| `[(250.0, 1)]`, `" INDIRIM10 "` | Kupon başında/sonunda boşluk (B12); kullanıcı yapıştırma hatası | 264.9 (indirim uygulandı). ValueError beklenir. Aykırı |
| `[(250.0, 1)]`, `"indirim10"` | Harf duyarlılığı (G3a, TD-20) | 264.9 (indirim uygulandı). ValueError beklenir. Aykırı |
| `[(200.0, 1)]`, `"Indirim10"` | Karışık harf büyüklüğü | 239.9, hata yok. ValueError beklenir. Aykırı |
| `[(300.0, 1)]`, `"50tl"` | Rakam içeren kuponda küçük harf | 289.9 (50 TL indirim uygulandı). ValueError beklenir. Aykırı |
| `[(120.0, 1)]`, `"kargobedava"` | Üçüncü kupon, küçük harf | 120.0 (kargo ücretsiz). ValueError beklenir. Aykırı |
| `[(200.0, 1)]`, `"ındirim10"` | Türkçe noktasız ı Unicode büyük harf çevirmede `I` olur | 239.9, hata yok. ValueError beklenir. Aykırı |
| `[(200.0, 1)]`, `"INDİRİM10"` | Türkçe noktalı İ | `ValueError: Geçersiz kupon`. Uygun |
| `[(150.0, 1)]`, `"   "` | Yalnız boşluk kupon | `ValueError`. Uygun |
| `[(150.0, 1)]`, `10` | Metin olmayan kupon (B9, TD-22) | `AttributeError: 'int' object has no attribute 'strip'`. ValueError beklenir. Aykırı |
| `[(300.0, 1)]`, `["50TL"]` | Birden fazla kupon denemesi (B14) | `AttributeError: 'list' object has no attribute 'strip'`. ValueError beklenir. Aykırı |
| `[(150.0, 1)]`, `False` | `None` ile karıştırılabilecek yanlış değer | `AttributeError: 'bool' object has no attribute 'strip'`. ValueError beklenir. Aykırı |
| `[(300.0, 1)]`, `b"50TL"` | Bayt dizisi kupon | `ValueError: Geçersiz kupon`. Uygun |
| `[(nan, 1)]`, `None` | `NaN` karşılaştırmaları hep yanlış (B13) | `nan` döndü, hata yok. ValueError beklenir. Aykırı |
| `[(inf, 1)]`, `None` | Sonsuz fiyat (B13) | `inf` döndü. B13 varsayımına göre ValueError beklenir (varsayıma aykırı; açık soru) |
| `[(-inf, 1)]`, `None` | Negatif sonsuz | `ValueError`. Uygun |
| `[(0.0, 1)]`, `None` | Fiyat sıfır sınırı (TD-26) | 39.9 (yalnız kargo). ValueError beklenir. Aykırı |
| `[(-0.0, 1)]`, `None` | Negatif sıfır | 39.9. ValueError beklenir. Aykırı |
| `[(50.0, 0)]`, `None` | Adet sıfır sınırı (TD-30) | 39.9. ValueError beklenir. Aykırı |
| `[(50.0, 2.0)]`, `None` | Tam değerli ondalıklı adet (B2, B17) | `ValueError: Adet 1-99 aralığında olmalıdır`. Uygun |
| `[(50.0, True)]`, `None` | `bool` bir `int` alt sınıfıdır (B17) | `ValueError`. Uygun |
| `[(True, 1)]`, `None` | Mantıksal fiyat | `ValueError`. Uygun |
| `[(Decimal('50.5'), 2)]`, `None` | Sayı türü kapsamı (B22: yalnızca `int` ve `float`) | `ValueError`. B22'ye göre uygun (`complex` de `ValueError`) |
| `[[50.0, 2]]`, `None` | Ürün olarak liste (B8, B18) | `ValueError: Her ürün (fiyat, adet) çifti olmalıdır`. Uygun |
| `[(50.0, 2, 1)]`, `None` | 3 elemanlı tuple | `ValueError`. Uygun |
| `((50.0, 2),)`, `None` | Sepet olarak tuple (B18) | `ValueError` ("Sepet boş olamaz" iletisi yanıltıcı). Uygun (ileti notu) |
| `[namedtuple(50.0, 2)]`, `None` | Tuple alt sınıfı (B18) | 139.9. Uygun (kabul edilmesi beklenir) |
| `[(50.0, 10**20)]`, `None` | Çok büyük adet | `ValueError`. Uygun |
| `[(1e308, 99)]`, `None` | Çok büyük fiyat, taşma (B21) | `inf`. Sonlu sonuç beklenir. Aykırı (düşük öncelik) |
| `[(10**30, 1)]`, `None` | Dev tamsayı fiyat | `1000000000000000000000000000000` (tip `int`, 2 ondalıklı değil). Gözlem (B19) |
| `[(0.1, 1), (0.2, 1)]`, `None` | Klasik 0,1 + 0,2 kayan nokta | 40.2. Uygun (30 + 39,90 → 40.20) |
| `[(0.1, 1)] * 1000`, `"KARGOBEDAVA"` | Çok satırlı ondalık birikim, 100 eşiği (B20) | 139.9. Beklenen 100.0 (gerçek ara toplam 100,00). Aykırı |
| `[(0.1, 1)] * 3000`, `"50TL"` | Aynı birikim, 300 eşiği | 339.9. Beklenen 289.90. Aykırı |
| `[(1.0, 1)] * 500`, `None` | 500 eşiğine çok satırla ulaşma | 500.0. Uygun |
| `[(1.0, 1)] * 499`, `None` | Eşiğin hemen altı | 538.9 (499 + 39,90). Uygun |
| `[(500.0, 1)]`, `"INDIRIM10"` | Kupon ve kargo eşiği etkileşimi (G4b, TD-55) | 489.9. Beklenen 450.00. Aykırı |
| `[(550.0, 1)]`, `"INDIRIM10"` | İndirim sonrası 495 < 500 | 534.9. Beklenen 495.00. Aykırı |
| `[(520.0, 1)]`, `"50TL"` | 50 TL indirim sonrası 470 < 500 | 509.9. Beklenen 470.00. Aykırı |
| `[(549.99, 1)]`, `"50TL"` | 500 komşuluğu | 539.89. Beklenen 499.99. Aykırı |
| `[(600.0, 1)]`, `"INDIRIM10"` | Kontrol: indirim sonrası da ≥ 500 | 540.0. Uygun |
| `[(200.0, 1)]`, `"INDIRIM10"` | Tam eşik 200 (TD-43) | 239.9 (indirim yok). Beklenen 219.90. Aykırı |
| `[(200.01, 1)]`, `"INDIRIM10"` | Eşiğin hemen üstü | 219.91. Uygun |
| `[(300.0, 1)]`, `"50TL"` | Tam eşik 300 | 289.9. Uygun |
| `[(100.0, 1)]`, `"KARGOBEDAVA"` | Tam eşik 100 | 100.0. Uygun |
| `[(10.125, 1)]`, `None` | Yarım kuruş (B11): 50,025 | 50.02. Yön yazılı değil; açık soru |
| `[(10.135, 1)]`, `None` | Yarım kuruş (B11): 50,035 | 50.03. Yön yazılı değil; açık soru |
| `[(0.005, 1)]`, `None` | Yarım kuruş: 39,905 | 39.91. Yön yazılı değil; açık soru |
| `[(500, 1)]`, `None` | Tamsayı fiyat, dönüş tipi (B19) | `500` (tip `int`). Değer doğru; gözlem |

## 4.4 Bulgular

Aşağıdaki gözlemler gereksinime (G0–G5) veya 1.2'deki varsayımlara aykırıdır. Hata raporu kimlikleri 07'dedir.

H-05 (bkz. 07): Kupon harf duyarlılığı uygulanmıyor. `"indirim10"`, `"Indirim10"`, `"50tl"`, `"kargobedava"` ve Türkçe `"ındirim10"` geçerli kupon gibi kabul ediliyor. Beklenen `ValueError` (G3a, B1, TD-20); gerçekleşen: `[(250.0, 1)]`, `"indirim10"` → 264.9 (indirim uygulandı). [E-A3–E-A6, E-A14, E-K3]

H-08 (bkz. 07): Kuponun başındaki ve sonundaki boşluklar kırpılarak kupon kabul ediliyor. `[(250.0, 1)]`, `" INDIRIM10 "` → 264.9 (indirim uygulandı), beklenen `ValueError` (B12 varsayımı; gereksinim sessiz, bkz. açık sorular). [E-A1, E-A7, E-K1]

H-02 (bkz. 07): INDIRIM10 tam 200,00 TL'de uygulanmıyor. `[(200.0, 1)]`, `"INDIRIM10"` → 239.9; beklenen 219.90 (G3b "en az 200", TD-43). 200,01'de doğru çalışıyor (219.91). [E-G15, E-K13, E-G16]

H-01 (bkz. 07): Kargo indirimden önceki ara toplama göre değil, indirim sonrası tutara göre belirleniyor. `[(500.0, 1)]`, `"INDIRIM10"` → 489.9, beklenen 450.00; `[(550.0, 1)]`, `"INDIRIM10"` → 534.9, beklenen 495.00; `[(520.0, 1)]`, `"INDIRIM10"` → 507.9, beklenen 468.00; `[(500.0, 1)]`, `"50TL"` → 489.9, beklenen 450.00; `[(520.0, 1)]`, `"50TL"` → 509.9, beklenen 470.00; `[(549.99, 1)]`, `"50TL"` → 539.89, beklenen 499.99; `[(555.55, 1)]`, `"INDIRIM10"` → 539.89, beklenen yaklaşık 500.00 (G4b, TD-55 ve benzerleri). [E-G1, E-G2, E-G4, E-G7, E-G8, E-G9, E-K12]

H-03 (bkz. 07): Fiyat 0 kabul ediliyor (iletisi "0'dan büyük olmalıdır" olduğu halde). `[(0.0, 1)]`, `None` → 39.9, beklenen `ValueError` (G1c, TD-26). `-0.0` için de aynı. [E-B7, E-B8, E-B9, E-K14]

H-04 (bkz. 07): Adet 0 kabul ediliyor. `[(50.0, 0)]`, `None` → 39.9, beklenen `ValueError` (G1d, TD-30). `[(50.0, 2), (50.0, 0)]` → 139.9 (0 adetli satır sessizce yok sayıldı). [E-C4, E-D13, E-K14]

H-06 (bkz. 07): Metin olmayan kupon `ValueError` yerine `AttributeError` fırlatıyor. `10`, `["50TL"]`, `False` → `AttributeError: '...' object has no attribute 'strip'`; beklenen `ValueError` (G0, G3e, B9, TD-22). [E-A9, E-A11, E-A12]

H-07 (bkz. 07): `NaN` fiyat kabul ediliyor ve sonuç `nan` oluyor. `[(float('nan'), 1)]`, `None` → `nan`; beklenen `ValueError` (G1c: NaN "0'dan büyük" koşulunu sağlamaz, bu doğrudan gereksinimden çıkar, kesin ihlal). `inf` fiyat `inf` sonuç veriyor; bu kısım yalnızca B13 varsayımına dayanır (sonlu olmayan fiyat geçersizdir), gereksinim `inf` için açık değildir (açık soru 2). Çok büyük fiyatlarda taşma `inf` (iki satır, kuponsuz) veya INDIRIM10 ile `nan` (inf − inf) üretiyor (B21, düşük öncelik). [E-B1, E-B2, E-B4, E-B5, E-B14, E-B15, E-K16]

H-09 (bkz. 07): Çok satırlı ondalık sepetlerde kayan nokta birikimi eşik kararını bozuyor. 1000 satır × 0,10 TL (gerçek toplam 100,00) + KARGOBEDAVA → 139.9, beklenen 100.00; 3000 satır × 0,10 TL (gerçek toplam 300,00) + `50TL` → 339.9, beklenen 289.90 (G2, G3c, G3d, B20). Tek satırlı kontrol (100.0 → 100.0) doğru, yani sorun satır birikiminden geliyor. Gerçek bir müşteri sepeti için olasılığı düşük. [E-K0, E-K4, E-K5, E-K6]

Açık sorular:
1. Kupon başı/sonu boşluk (B12): Gereksinim yalnızca harf duyarlılığını söylüyor. Boşluk kırpmak bilinçli bir kolaylık olabilir mi? Kırpma "kullanıcı dostu" sayılırsa bu bulgu H-08'den çıkarılabilir; ancak harf duyarlılığı ihlalinden ayrı bir karar gerektirir. Varsayım B12 `ValueError`'dur.
2. `inf` fiyat: 0'dan büyük olduğu için gereksinimle doğrudan çelişmez, ama sonuç anlamsız (`inf`). B13 varsayımı bunu geçersiz sayıyor; gereksinim `inf` için açık değildir, bu yüzden H-07'nin `inf` kısmı varsayıma dayanır, `NaN` kısmı ise kesin ihlaldir.
3. Yarım kuruş yuvarlaması (B11): 10,125 + 39,90 → 50.02, 10,135 + 39,90 → 50.03, 0,005 + 39,90 → 39.91. Yön tutarsız görünüyor (ikili gösterim nedeniyle). G5 yarım duruma hangi yönün uygulanacağını söylemiyor.
4. Dönüş tipi (B19): Tam sayı fiyatlarda sonuç `int` (örn. `500`, `100`). G5 "2 ondalık basamağa yuvarlanır" diyor; değer doğru, tip `float` değil.
5. Hata iletileri: Tuple, üreteç, sözlük ve metin sepetleri için "Sepet boş olamaz" iletisi veriliyor, oysa sepet boş değil, liste değil. İleti gereksinime ait değil, kullanıcı deneyimi gözlemi.
6. Argümansız çağrı ve fazla argüman `TypeError` veriyor; G0 bu durumu kapsıyor mu (geçersiz girdi mi, çağrı hatası mı)?

## 4.5 Sonraki oturum için fikirler

- Kupon yazımı: Daha fazla Unicode varyantı (Kelvin işareti, `ß` gibi büyük harf çevirmede uzunluğu değişen karakterler, sıfır genişlikli boşluk, `INDIRIM10` önüne/arkasına görünmez karakter).
- Birden fazla kupon: Kupon alanına `"INDIRIM10,50TL"` veya `"INDIRIM10 50TL"` gibi birleşik metinler.
- Eşik komşularında ondalık sepetler: 199,995; 299,995; 99,995 gibi yarım kuruşlu ara toplamlar ve çok satırlı sepetlerle kuponların etkisi.
- Her kupon için kargo etkileşimi: KARGOBEDAVA ve 500 üstü sepetlerin tüm kupon çiftleriyle sistematik taraması; her kupon için eşiğin hemen altı/üstü.
- Rastgele (özellik tabanlı) test: `hypothesis` ile rastgele geçerli sepetlerde "genel toplam > 0", "toplam ≤ ara toplam + 39,90", "kargo yalnızca ara toplama bağlıdır" gibi değişmezlerin (B15, B16) sınanması.
- Büyük sepet performansı: 10⁶ satır; yineleme süresi ve bellek.
- Farklı tuple alt sınıfları, özel sayı türleri (`numpy.float64`, `fractions.Fraction`) ve `int` alt sınıfları.
- Girdi değişmezliği: Sepet listesinin çağrıdan sonra değişmediği (bu oturumda tek örnekle doğrulandı [E-J1]) birden fazla durumda.
