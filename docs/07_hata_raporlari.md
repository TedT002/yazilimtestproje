# 7. Hata raporları ve değerlendirme

> Issue: #12, #13 · Sorumlu: test yöneticisi (+ hepsi)

## 7.1 Hata raporları

Her rapor Ek A şablonunu izler. Tekrar üretme komutları proje kökünden, kopyala-yapıştır çalışacak biçimde verilmiştir; her komutun çıktısı `kanitlar/H-0x.txt` dosyasında kayıtlıdır (komutlar gerçekten çalıştırılmış, çıktı düzenlenmemiştir). Beklenen sonuçlar gereksinimlerden (G0–G5) ve 01 numaralı bölümdeki (1.2) varsayımlardan hesaplanmıştır, kodun davranışından değil. Raporlar davranışı anlatır, hatanın koddaki yeri hakkında tahmin içermez. ValueError beklenen durumlarda, "gerçekleşen" ValueError fırlatılmadığını (bir değer döndüğünü) veya başka bir istisnanın fırlatıldığını belirtir.

### 7.1.0 Özet tablo

Raporlar kabaca etki sırasına göre dizilmiştir (önce müşteriden fazla para alan veya hak edileni vermeyen hatalar). Önem derecesi hatanın müşteriye/işletmeye etkisini, öncelik düzeltilme sırasını gösterir.

| H | Başlık | Önem | Öncelik | Bulan teknik(ler) | TD'ler |
|---|---|---|---|---|---|
| H-01 | Kargo ücreti, indirimden önceki ara toplama göre değil indirim sonrası tutara göre belirleniyor | Yüksek | Yüksek | BVA (2 ve 3 değerli), karar tablosu 2, keşif | TD-55, TD-56, TD-66, TD-67 |
| H-02 | INDIRIM10 kuponu ara toplam tam 200,00 TL iken uygulanmıyor | Yüksek | Yüksek | BVA (2 değerli), keşif | TD-43 |
| H-03 | Birim fiyat 0 kabul ediliyor | Orta | Orta | BVA (2 değerli), keşif | TD-26 |
| H-04 | Adet 0 kabul ediliyor | Orta | Orta | BVA (2 değerli), keşif | TD-30 |
| H-05 | Kupon harf duyarlılığı uygulanmıyor: küçük harfli veya karışık harfli kuponlar geçerli sayılıyor | Orta | Orta | Denklik payı, keşif | TD-20 |
| H-06 | Metin olmayan kupon ValueError yerine AttributeError fırlatıyor | Düşük | Orta | Denklik payı, keşif | TD-22 |
| H-07 | NaN fiyat kabul ediliyor ve sonuç NaN dönüyor (kesin ihlal); sonsuz (inf) fiyat da kabul ediliyor (B13 varsayımına dayalı) | Orta | Orta | Keşif | (yok) |
| H-08 | Kuponun başındaki ve sonundaki boşluklar kırpılarak kupon geçerli sayılıyor | Düşük | Düşük | Beyaz kutu ek test, keşif | TD-B04 |
| H-09 | Çok satırlı ondalık sepetlerde kayan nokta birikimi eşik kararını bozuyor | Düşük | Düşük | Keşif | (yok) |

Başarısız otomatik testlerin aynı kök nedene göre gruplaması 03 numaralı bölümde (3.1 Sonuçlar) özetlenmiştir: H-01 dört testte (TD-55, TD-56, TD-66, TD-67), H-05 ve H-08 kupon normalizasyonu kaynaklı olarak TD-20 ve TD-B04'te görülür (H-08 gereksinimin sessiz kaldığı bir nokta olduğu için ayrı raporlanmıştır); H-07 ve H-09 ise keşif oturumunda tespit edilmiştir.

### H-01

| Alan | İçerik |
|---|---|
| Kimlik | H-01 |
| Başlık | Kargo ücreti, indirimden önceki ara toplama göre değil indirim sonrası tutara göre belirleniyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G4 (kargo indirimden önceki ara toplama göre), G5; TK-16; TD-55, TD-56, TD-66, TD-67 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(500.0, 1)], 'INDIRIM10'))"` → beklenen 450.0, gerçekleşen 489.9<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(550.0, 1)], 'INDIRIM10'))"` → beklenen 495.0, gerçekleşen 534.9<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(520.0, 1)], '50TL'))"` → beklenen 470.0, gerçekleşen 509.9<br>5. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(500.0, 1)], None))"` → kontrol: kuponsuz 500.0 (doğru)<br>6. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(600.0, 1)], 'INDIRIM10'))"` → kontrol: indirim sonrası da ≥ 500 ise 540.0 (doğru)<br>7. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_bva_ara_toplam_esikleri[TD-55]" "tests/test_sepet.py::test_bva_ara_toplam_esikleri[TD-56]" "tests/test_sepet.py::test_karar_tablosu_2_kargo[TD-66]" "tests/test_sepet.py::test_karar_tablosu_2_kargo[TD-67]" -q --tb=short` |
| Beklenen sonuç | Ara toplam 500,00 TL, kupon INDIRIM10: ara toplam 500'e eşit olduğu için kargo 0 TL; indirim 50,00 TL; genel toplam 450.00. Ara toplam 550 TL için 495.00, 520 TL ve 50TL için 470.00. |
| Gerçekleşen sonuç | 489.9 (500 − 50 + 39,90). Kargo ücreti, indirim sonrası tutar 500 TL'nin altına düştüğünde eklenmiş. Aynı davranış 550 TL (534.9) ve 520 TL / 50TL (509.9) için de görülüyor. Kuponsuz sepet ve indirim sonrası da 500 TL ve üzeri kalan sepet (600 TL) doğru hesaplanıyor. |
| Önem derecesi (severity) | Yüksek. Etkilenen müşteri tek siparişte 39,90 TL fazla öder (yanlış tutarda ödeme). Hata, kuponun en çok işe yaradığı 500–555 TL aralığındaki sepetlerde ortaya çıkar ve iki indirim kuponunu da kapsar. Sistem çökmez, ancak para hesabı yanlıştır. |
| Öncelik (priority) | Yüksek. Riskler arasında en yüksek ikinci düzeyde (R2, 16) ve doğrudan müşteriden fazla para alınmasına yol açıyor; ilk düzeltilecekler arasında olmalı. |
| Hatayı bulan teknik | Sınır değer analizi (TD-55 2 değerli kümede, TD-56 3 değerli kümenin eklediği değerdir), karar tablosu 2 (TD-66, TD-67, sütun S3), keşif testi. Karar tablosu 1 bulamadı (7.2'de açıklanıyor). |
| Kanıt | `kanitlar/H-01.txt` |

### H-02

| Alan | İçerik |
|---|---|
| Kimlik | H-02 |
| Başlık | INDIRIM10 kuponu ara toplam tam 200,00 TL iken uygulanmıyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G3 (INDIRIM10: ara toplam en az 200 TL), TK-09; TD-43 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(200.0, 1)], 'INDIRIM10'))"` → beklenen 219.9, gerçekleşen 239.9<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(200.01, 1)], 'INDIRIM10'))"` → kontrol: 219.91 (doğru)<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(199.99, 1)], 'INDIRIM10'))"` → kontrol: 239.89 (doğru, kupon yok sayılır)<br>5. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_bva_ara_toplam_esikleri[TD-43]" -q --tb=short` |
| Beklenen sonuç | Ara toplam 200,00 TL "en az 200" koşulunu sağlar; %10 indirim (20,00 TL) uygulanır, kargo 39,90 TL eklenir: 200 − 20 + 39,90 = 219.90. |
| Gerçekleşen sonuç | 239.9: kupon etkisiz kalmış, indirim uygulanmamış (200,00 + 39,90). Ara toplam 200,01 TL ve üzerinde indirim uygulanıyor, 199,99 TL'de yok sayılması doğru. |
| Önem derecesi (severity) | Yüksek. Müşteri hak ettiği 20 TL indirimi alamaz. Hata yalnızca tam 200,00 TL'de görünür, ancak 200 TL gerçek sepetlerde sık rastlanan yuvarlak bir tutardır ve kuralı "en az" olarak ilan eden bir kampanyayı doğrudan ihlal eder. |
| Öncelik (priority) | Yüksek. Eşik risklerinin (R1, en yüksek düzey 20) en net örneği; tek bir değere özgü, kolay yeniden üretilir. |
| Hatayı bulan teknik | Sınır değer analizi (TD-43, 2 değerli kümede; 3 değerli küme aynı test durumunu içerir). Keşif testi. Denklik payları ve karar tabloları bulamadı: 250, 150 ve 270 TL gibi eşikten uzak değerler doğru çalışıyor. |
| Kanıt | `kanitlar/H-02.txt` |

### H-03

| Alan | İçerik |
|---|---|
| Kimlik | H-03 |
| Başlık | Birim fiyat 0 kabul ediliyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G1 (birim fiyat 0'dan büyük), G0, TK-03; TD-26 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(0.0, 1)], None))"` → beklenen ValueError, gerçekleşen 39.9<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(0, 1)], None))"` → beklenen ValueError, gerçekleşen 39.9 (tamsayı 0)<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(0.01, 1)], None))"` → kontrol: 39.91 (geçerli en küçük fiyat)<br>5. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_bva_birim_fiyat[TD-26]" -q --tb=short` |
| Beklenen sonuç | ValueError fırlatılır; sıfır fiyat "0'dan büyük" koşulunu sağlamaz. |
| Gerçekleşen sonuç | ValueError fırlatılmıyor; 39.9 döndürülüyor (yalnızca kargo ücreti). Hem float 0.0 hem tamsayı 0 kabul ediliyor. Hata iletisi "Birim fiyat 0'dan büyük olmalıdır" olduğu halde 0 geçiyor. |
| Önem derecesi (severity) | Orta. Ürünü bedelsiz sipariş edilebilir hale getirir ve sistem bunu kabul eder; para kaybı doğrudan değil (kargo tahsil edilir), ancak yanlış veri sipariş sürecine girer. |
| Öncelik (priority) | Orta. Sınır değerine özgü, basit bir düzeltmedir; R3 (12) kapsamında. |
| Hatayı bulan teknik | Sınır değer analizi (TD-26, 2 değerli kümede), keşif testi. |
| Kanıt | `kanitlar/H-03.txt` |

### H-04

| Alan | İçerik |
|---|---|
| Kimlik | H-04 |
| Başlık | Adet 0 kabul ediliyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G1 (adet 1–99 arasında tam sayı), G0, TK-05; TD-30 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(1.0, 0)], None))"` → beklenen ValueError, gerçekleşen 39.9<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(1.0, 1)], None))"` → kontrol: 40.9 (geçerli en küçük adet)<br>4. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_bva_adet[TD-30]" -q --tb=short` |
| Beklenen sonuç | ValueError fırlatılır; 0, 1–99 aralığının dışındadır. |
| Gerçekleşen sonuç | ValueError fırlatılmıyor; 39.9 döndürülüyor. Sıfır adetli satır sessizce toplamdan düşüyor. Adet 100 ve 150 için ValueError fırlatılıyor, yani yalnızca alt sınır hatalı. |
| Önem derecesi (severity) | Orta. Anlamsız (sıfır adetli) satırlar kabul edilir; sipariş içeriği ile fatura tutarı tutarsızlaşabilir. Finansal etki sınırlıdır. |
| Öncelik (priority) | Orta. Alt sınırda tek değere özgü; R3 (12) kapsamında, düşük maliyetle düzeltilir. |
| Hatayı bulan teknik | Sınır değer analizi (TD-30, 2 değerli kümede), keşif testi. |
| Kanıt | `kanitlar/H-04.txt` |

### H-05

| Alan | İçerik |
|---|---|
| Kimlik | H-05 |
| Başlık | Kupon harf duyarlılığı uygulanmıyor: küçük harfli veya karışık harfli kuponlar geçerli sayılıyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G3 (kuponlar harf duyarlıdır), G0, B1, TK-13; TD-20 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], 'indirim10'))"` → beklenen ValueError, gerçekleşen 264.9 (indirim uygulandı)<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(350.0, 1)], '50tl'))"` → beklenen ValueError, gerçekleşen 339.9 (50 TL indirim uygulandı)<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(150.0, 1)], 'kargobedava'))"` → beklenen ValueError, gerçekleşen 150.0 (kargo ücretsiz)<br>5. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], 'Indirim10'))"` → beklenen ValueError, gerçekleşen 264.9<br>6. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], 'ındirim10'))"` → Türkçe noktasız ı ile; beklenen ValueError, gerçekleşen 264.9<br>7. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], 'INDIRIM20'))"` → kontrol: listede olmayan kupon ValueError (doğru)<br>8. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_denklik_gecersiz_paylar[TD-20]" -q --tb=short` |
| Beklenen sonuç | B1 varsayımına göre `indirim10` listede olmayan bir kupondur: ValueError fırlatılır. Aynısı `50tl`, `kargobedava`, `Indirim10` ve `ındirim10` için geçerlidir (büyük/küçük harf farkı ve farklı karakter). |
| Gerçekleşen sonuç | Hiçbirinde ValueError fırlatılmıyor; üç kupon da harfler büyütülerek geçerli kupon gibi işleniyor. Türkçe noktasız `ı` ile yazılmış `ındirim10` da `INDIRIM10` gibi çalışıyor (keşif testinde ayrıca bulundu). Büyük harfli tam eşleşme olmayan, listede bulunmayan kuponlar (`INDIRIM20`) doğru şekilde reddediliyor. Not: B1, "harf duyarlılığı farklı yazımın listede olmayan kupon olduğu" varsayımına dayanır. |
| Önem derecesi (severity) | Orta. Kampanya kuralı (kupon kodu tam eşleşme) uygulanmıyor; farklı yazımlarla indirim alınabilir. Doğrudan finansal etki, her kuponun kendi indirim miktarı kadardır ve kuponu zaten bilen kullanıcı tarafından kullanılır. |
| Öncelik (priority) | Orta. Gereksinim açıkça yazıyor, R4 (9) kapsamında; düzeltmesi kolay. |
| Hatayı bulan teknik | Denklik payı (TD-20, DP-K6), keşif testi (yalnızca `ındirim10` (noktasız ı) varyantını keşif buldu). |
| Kanıt | `kanitlar/H-05.txt` |

### H-06

| Alan | İçerik |
|---|---|
| Kimlik | H-06 |
| Başlık | Metin olmayan kupon ValueError yerine AttributeError fırlatıyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G0 (tüm geçersiz girdiler için ValueError), G3, B9, TK-12; TD-22 |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(150.0, 1)], 10))"` → beklenen ValueError, gerçekleşen AttributeError: 'int' object has no attribute 'strip'<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(150.0, 1)], 0))"` → beklenen ValueError, gerçekleşen AttributeError ('int')<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(150.0, 1)], ['INDIRIM10']))"` → beklenen ValueError, gerçekleşen AttributeError ('list')<br>5. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(150.0, 1)], 'INDIRIM20'))"` → kontrol: metin ama listede olmayan kupon ValueError (doğru)<br>6. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_denklik_gecersiz_paylar[TD-22]" -q --tb=short` |
| Beklenen sonuç | Her geçersiz girdi için ValueError (G0, B9). |
| Gerçekleşen sonuç | AttributeError fırlatılıyor (`'int' object has no attribute 'strip'`, liste için `'list' ...`). Çağıran kod yalnızca ValueError yakalıyorsa beklenmeyen bir istisnayla karşılaşır. Sistem yanlış bir sonuç döndürmüyor, hata veriyor. |
| Önem derecesi (severity) | Düşük. Yanlış hesap yapılmıyor; yalnızca istisna türü gereksinime aykırı. Geçersiz girdinin kendisi reddediliyor. |
| Öncelik (priority) | Orta. G0 doğrudan ihlal edildiği için düzeltilmeli; ama müşteriye etkisi yoktur. R5 (8) kapsamında. |
| Hatayı bulan teknik | Denklik payı (TD-22, DP-K8), keşif testi (`False` kuponu da aynı hatayı veriyor). |
| Kanıt | `kanitlar/H-06.txt` |

### H-07

| Alan | İçerik |
|---|---|
| Kimlik | H-07 |
| Başlık | NaN fiyat kabul ediliyor ve sonuç NaN dönüyor (kesin ihlal); sonsuz (inf) fiyat da kabul ediliyor (B13 varsayımına dayalı) |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G1 (birim fiyat 0'dan büyük), G0, B13, B21, TK-03; keşif testi (ilişkili TD yok) |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(float('nan'), 1)], None))"` → beklenen ValueError, gerçekleşen nan<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(float('inf'), 1)], None))"` → B13 varsayımına göre beklenen ValueError, gerçekleşen inf<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(float('-inf'), 1)], None))"` → kontrol: ValueError (doğru)<br>5. İlgili pytest testi yok (keşif oturumunda `kanitlar/kesif_betik_1.py` E-B1, E-B2, E-B4 ile doğrulandı). |
| Beklenen sonuç | NaN "0'dan büyük" koşulunu sağlamaz: ValueError. inf için B13 varsayımı: sonlu olmayan fiyat geçersizdir, ValueError. |
| Gerçekleşen sonuç | NaN için ValueError fırlatılmıyor, fonksiyon `nan` döndürüyor. `inf` için `inf` döndürüyor. Negatif sonsuz doğru şekilde reddediliyor. |
| Önem derecesi (severity) | Orta. NaN fiyat gereksinimden doğrudan geçersizdir (kesin ihlal) ve sonuç sessizce anlamsız bir sayı olur; inf ise B13 varsayımına dayanan ikinci derecede bir bulgudur. Gerçek bir müşteri girdisi olma olasılığı düşüktür (genelde harici veri kaynağı hatası). |
| Öncelik (priority) | Orta. NaN kısmı kesin ihlal olduğu için düzeltilmeli; inf kısmı karar gerektirir (bkz. 4.4 açık sorular). |
| Hatayı bulan teknik | Keşif testi (`kanitlar/kesif_betik_1.py` E-B1, E-B2, E-B4). Kara kutu modeli bu pay için temsilci içermiyordu. |
| Kanıt | `kanitlar/H-07.txt` |

### H-08

| Alan | İçerik |
|---|---|
| Kimlik | H-08 |
| Başlık | Kuponun başındaki ve sonundaki boşluklar kırpılarak kupon geçerli sayılıyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G3, B12 (varsayım: boşluklu kupon listede olmayan kupondur), TK-12; TD-B04. Gereksinim bu konuda sessizdir. |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], ' INDIRIM10 '))"` → B12'ye göre beklenen ValueError, gerçekleşen 264.9 (indirim uygulandı)<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], 'INDIRIM10'))"` → kontrol: temiz kupon 264.9<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(250.0, 1)], None))"` → kontrol: kuponsuz 289.9<br>5. İlgili pytest testleri: `python3 -m pytest "tests/test_sepet.py::test_beyaz_kutu_ek_testler[TD-B04]" -q --tb=short` |
| Beklenen sonuç | B12 varsayımına göre ValueError. Önemli: G3 boşluk konusunda bir şey söylemiyor; beklenen sonuç gereksinimden değil test yöneticisinin varsayımından gelir. |
| Gerçekleşen sonuç | ValueError fırlatılmıyor; boşluklar kırpılıp kupon geçerli sayılıyor, 250 TL için 264.9 (indirim uygulandı). `\tINDIRIM10\n` gibi diğer boşluk karakterleri de kırpılıyor. |
| Önem derecesi (severity) | Düşük. Gereksinim sessiz olduğu için bu bir gereksinim ihlali olmayabilir; yalnızca B12 varsayımına aykırıdır. Kullanıcı kolaylığı olarak savunulabilir. Önem derecesi bilinçli olarak düşük tutulmuştur. |
| Öncelik (priority) | Düşük. Önce ürün sahibinden karar alınmalı (kırpma kabul edilebilir mi); karar "hayır" ise H-05 ile birlikte düzeltilmelidir. |
| Hatayı bulan teknik | Beyaz kutu ek test (TD-B04), keşif testi. Kara kutu modelinde böyle bir pay yoktu. |
| Kanıt | `kanitlar/H-08.txt` |

### H-09

| Alan | İçerik |
|---|---|
| Kimlik | H-09 |
| Başlık | Çok satırlı ondalık sepetlerde kayan nokta birikimi eşik kararını bozuyor |
| Tarih ve raporlayan | 2026-12-01, Test yöneticisi (Leyla, @lilahoshi) |
| Test nesnesi ve ortam | sistemler/sepet.py (`sepet_toplami`), Python 3.12.13, Linux x86_64, pytest 9.2.0 |
| İlgili gereksinim ve test durumu | G2, G3 (KARGOBEDAVA ≥ 100, 50TL ≥ 300), B20, B5; keşif testi (ilişkili TD yok) |
| Tekrar üretme adımları | 1. Proje kökünde bir terminal açın (`python3 --version` → Python 3.12.13).<br>2. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(0.1, 1)] * 1000, 'KARGOBEDAVA'))"` → beklenen 100.0, gerçekleşen 139.9<br>3. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sum([0.1] * 1000))"` → bilgisayar toplamı 99.9999999999986 (100 değil)<br>4. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(100.0, 1)], 'KARGOBEDAVA'))"` → kontrol: tek satır 100.0 (doğru)<br>5. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(0.1, 1)] * 3000, '50TL'))"` → beklenen 289.9, gerçekleşen 339.9<br>6. `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(300.0, 1)], '50TL'))"` → kontrol: tek satır 289.9 (doğru)<br>7. İlgili pytest testi yok (yalnızca keşif testinde bulundu). |
| Beklenen sonuç | 1000 satır × 0,10 TL gerçek ara toplam 100,00 TL'dir; KARGOBEDAVA minimumu (100 TL) sağlanır, kargo ücretsiz: 100.00. 3000 satır × 0,10 TL ara toplam 300,00 TL; 50TL uygulanır: 300 − 50 + 39,90 = 289.90. |
| Gerçekleşen sonuç | 139.9 ve 339.9: kuponlar uygulanmıyor, çünkü ara toplam kayan noktada 99.9999999999986 ve 299.9999999999997 olarak birikiyor ve eşik karşılaştırması ≥ 100 / ≥ 300 koşulunu sağlamıyor. Aynı toplam tek satırla (100.0 ve 300.0) verilince doğru çalışıyor. Not (B5 ile ilişki): 01'deki B5 "eşik karşılaştırmaları yuvarlanmamış ara toplamla yapılır" der; bu, ara toplamın matematiksel değeridir. 99.9999999999986 gerçek ara toplam değil, ikili kayan noktanın toplama hatasıdır. Bu bulgu B5 ile çelişmez, yalnızca B5'in kayan nokta gösteriminde fiilen uygulanamayabileceğini gösterir. |
| Önem derecesi (severity) | Düşük. Etki yalnızca çok sayıda (örneğin 1000) ondalık satırlı sepette gözlenmiştir; gerçek müşteri sepetlerinde karşılaşma olasılığı çok düşüktür. Etkilenen müşteri hak ettiği kuponu alamaz. |
| Öncelik (priority) | Düşük. Pratik olasılık düşük; ondalık aritmetiğine (ör. `decimal`) geçme kararı gerektirir. R6 (6) kapsamında. |
| Hatayı bulan teknik | Yalnızca keşif testi. Kara kutu testleri tek ürünlü sepetlerle yazıldığı için bu hatayı modellemedi. |
| Kanıt | `kanitlar/H-09.txt` |

## 7.2 Değerlendirme

### 7.2.1 Kara kutu tekniklerinin katkısı

> Issue: #18 · Sorumlu: kara kutu (@TedT002)
>
> Kaynak: `kanitlar/01_pytest_ilk_calistirma_kara_kutu.txt` (TD-01 – TD-75: 66 geçti, 9 başarısız). Her TD'nin hangi teknikten geldiği 02_kara_kutu.md'deki numara aralığından bellidir. Hata numaraları (H-xx) 7.1'deki raporlarla eşleştirilmiştir.

| Teknik | Test durumları | TD sayısı | Başarısız TD'ler | Bulunan hatalar | Yorum |
|---|---|---|---|---|---|
| Denklik payları | TD-01 – TD-22 | 22 | TD-20, TD-22 | H-05 (kupon harf duyarsız); H-06 (metin olmayan kupon `AttributeError` fırlatıyor) | Bulduğu iki hata da yalnızca bu teknikte var: geçersiz kupon payları (DP-K6, DP-K8) başka hiçbir teknikte denenmedi. Fiyat 0 ve adet 0 hatalarını kaçırdı, çünkü geçersiz pay temsilcileri sınırdan uzak seçildi (−5, −3). |
| Sınır değer analizi, 2 değerli | 2.2.2'de "2 değerli = E" olan satırlar (TD-08, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 55) | 18 değer | TD-26, TD-30, TD-43, TD-55 | H-03 (fiyat 0); H-04 (adet 0); H-02 (INDIRIM10 tam 200 TL); H-01 (kargo indirim sonrası tutara göre) | En verimli teknik: 18 değerle 4 ayrı hata. Hataların üçü (fiyat 0, adet 0, 200 eşiği) yalnızca tam sınır değerinde görünüyor ve başka hiçbir kara kutu tekniği bunları bulmadı. |
| Sınır değer analizi, 3 değerli (2 değerliye ek) | 2.2.2'de "2 değerli = H" olan satırlar (TD-24, 25, 28, 29, 32, 33, 36, 37, 40, 41, 44, 45, 48, 49, 52, 53, 56) | 17 değer | TD-56 | Yeni hata yok (TD-56, H-01'in ikinci kanıtı) | 17 ek değer yeni bir hata bulmadı. Bu koddaki hatalar sınırın iç tarafında (≥ yerine >, 0 dahil) olduğu için 2 değerli küme yetti. |
| Karar tablosu 1 (kupon ve indirim) | TD-57 – TD-64 | 8 | — | Yok | Hiç hata bulmadı. Her kural için eşikten uzak birer temsilci değer seçildi (ör. KT1-K4 ara 270 ile denendi); INDIRIM10'un 200 eşiğindeki hata yalnızca tam 200'de görünüyor. Kupon metnine (harf, boşluk, tip) dair hatalar ise tablonun koşullarında yok. |
| Karar tablosu 2 (kargo) | TD-65 – TD-75 | 11 | TD-66, TD-67 | H-01 (kargo indirim sonrası tutara göre — 2 değerli BVA'nın TD-55'te bulduğu hata) | Hatayı yalnızca birleştirilen S3 sütununun ayrı testleri buldu. Sadeleştirilmiş tablo için kural başına tek test yazılsaydı KT2-K1, kuponsuz S1 (TD-65) ile denenecek ve hata kaçacaktı. |

Sorulara cevaplar:

- Yalnızca 3 değerli BVA'nın eklediği değerlerle bulunan hata var mı? Yok. 3 değerli BVA'nın tek başarısız testi TD-56, 2 değerli TD-55'in zaten gösterdiği kargo hatasını tekrar gösterdi. 3 değerli BVA bu sistemde 17 ek test maliyetine karşılık yeni bir hata getirmedi. Yine de gereksiz değildi: sınır koşulu tek noktayı kontrol eden bir karşılaştırmayla yazılmış olsaydı (ör. `adet == 100 ise hata ver`, bkz. 2.2.3) hatayı yalnızca 3 değerli kümenin eklediği değerler (101) yakalardı. Bu kodda böyle bir hata yoktu.
- KT2'de birleştirilen sütun testleri ek hata buldu mu? Evet, sadeleştirmenin riskine somut örnek. S1, S3, S5 "kupon sonucu değiştirmez" varsayımıyla tek kurala (KT2-K1) birleştirildi. Kod bu varsayımı tam S3'te bozuyor: indirim kuponu tutarı 500'ün altına düşürünce kargo ekleniyor (TD-66, TD-67). Kural başına tek test yazılsaydı hata kaçardı.
- Hiç hata bulmayan teknik hangisi, neden? Karar tablosu 1. Koddaki kupon mantığının kural düzeyindeki davranışı (hangi kupon hangi indirimi verir, eşik altında kupon yok sayılır) doğru. Hatalar ya eşiğin tam üstünde (BVA'nın alanı) ya da kupon metninin biçiminde (denklik paylarının alanı) duruyor. Yani hata bu tekniğin modellediği bölgede değildi.
- Aynı hatayı birden fazla teknik bulduysa hangisi daha ucuz buldu? Birden fazla teknikle bulunan tek hata kargo hatası. 2 değerli BVA onu 18 değerden birinde (TD-55), KT2 ise 11 testten ikisinde (TD-66, TD-67) buldu. Ama KT2'nin sadeleştirilmiş hali (4 test) hatayı bulamazdı; bulabilmek için birleştirilen sütunları ayrıca test etmek gerekti. BVA bu hata için daha ucuz.
- Kara kutu testlerinin bulamadığı, yalnızca dal kapsaması veya keşif testiyle bulunan hata var mı? Bir tane: kuponun baş ve son boşluklarının silinmesi. Bunu beyaz kutu kod okuması buldu (TD-B04, bkz. 7.2.2). Kara kutu modelinde kupon için "boşluk içeren metin" diye bir pay yoktu; bu, denklik paylarını türetirken metin girdilerinin biçimine (boşluk, harf büyüklüğü, tip) yeterince bakmadığımızı gösteriyor. Dal kapsaması ölçümünün kendisi yeni hata bulmadı. Ayrıca keşif testi (#10), kara kutu ve beyaz kutu testlerinin modellemediği H-07 (`NaN`/`inf` fiyat) ve H-09 (çok satırlı ondalık sepetlerde kayan nokta birikimi) hatalarını bulmuştur.

Özet: 7 hatanın 6'sını kara kutu teknikleri buldu. 2 değerli BVA en çok hatayı (4) en az testle buldu; denklik payları başka hiçbir tekniğin denemediği kupon hatalarını buldu. Karar tablosu 1 ve 3 değerli BVA'nın ek değerleri yeni hata bulmadı.

### 7.2.2 Beyaz kutu ve otomasyon katkısı

> Issue: #13 · Sorumlu: beyaz kutu ve otomasyon (@elanur-kilic)

#### Hangi hatayı hangi teknik buldu?

| Hata (kısa) | Başarısız TD'ler | Bulan teknik(ler) | Bulamayan, neden |
|---|---|---|---|
| Fiyat 0 kabul ediliyor | TD-26 | 2 değerli BVA | Denklik payı: DP-F2'nin temsilcisi −5 seçildi, 0 seçilmedi. Dal kapsaması: satır 15 iki yönde de kapsandı. |
| Adet 0 kabul ediliyor | TD-30 | 2 değerli BVA | Denklik payı: DP-A2'nin temsilcisi −3. Dal kapsaması: satır 17 tam kapsandı. |
| INDIRIM10 tam 200 TL'de uygulanmıyor | TD-43 | 2 değerli BVA | Karar tablosu 1: KT1-K4 testi ara 270 ile yapıldı, eşikte değil. Dal kapsaması: satır 29 tam kapsandı. |
| Kargo indirim sonrası tutara göre hesaplanıyor (G4) | TD-55, TD-56, TD-66, TD-67 | BVA (500 eşiği INDIRIM10 ile), karar tablosu 2 (birleştirilen S3 sütunu) | Sadeleştirilmiş KT2 için yalnızca kural başına bir test yazılsaydı ve KT2-K1 kuponsuz bir sepetle denenseydi bu hata kaçardı. Dal kapsaması: satır 41 tam kapsandı. |
| Kupon harf duyarsız | TD-20 | Denklik payı (DP-K6) | Dal kapsaması: satır 24'te dal yok. |
| Kuponun baş/son boşlukları siliniyor | TD-B04 | Beyaz kutu, kod okuma | Kara kutu modelinde boşluklu kupon payı yoktu. |
| Metin olmayan kupon `ValueError` yerine `AttributeError` fırlatıyor | TD-22 | Denklik payı (DP-K8) | Dal kapsaması: eksik kontrol kodda olmadığı için ölçülemez. |

#### Hangi teknik hiçbir şey bulmadı?

- Dal kapsaması ölçümünün kendisi. İlk ölçüm %100 çıktı; kapsanmayan dal olmadığı için "eksik dal → yeni test → yeni hata" zinciri hiç çalışmadı. Yalnızca geçen 13 testle de %100 dal kapsamasına ulaşılabildi (kanitlar/03, kanitlar/04). Kapsama bize testlerin kodu yeterince çalıştırdığını söyledi ama tek bir hatayı göstermedi.
- 3 değerli BVA'nın 2 değerliye eklediği değerler yeni bir hata bulmadı. TD-56 (500,01) başarısız oldu ama aynı hatayı 2 değerli TD-55 zaten göstermişti.
- Kod okumayla eklenen beyaz kutu testlerinden yalnızca TD-B04 hata buldu. TD-B01, TD-B02, TD-B03 ve TD-B05 geçti: bu kontroller kodda doğru yazılmış.

#### Bir dahaki sefere neyi farklı yapardık?

- Denklik paylarında geçersiz pay temsilcisini, payın geçerli paya en yakın değerinden seçmek (fiyat için −5 yerine 0). Böylece BVA'ya kalmadan denklik paylarıyla da yakalanırdı. Öte yandan o zaman payın "içini" temsil eden bir değer denenmemiş olurdu; ikisi birlikte yazılmalı.
- Beyaz kutu analizinde dal kapsamasına ek olarak koşul kapsaması da ölçmek (`or` ile bağlı alt koşullar). Bunu elle yaptık (TD-B01 – TD-B03).
- Kupon gibi metin girdiler için hata tahmini listesine boşluk, harf büyüklüğü ve tip hatalarını baştan koymak. TD-B04'teki boşluk durumu bu sayede kara kutu aşamasında bulunurdu.

### 7.2.3 Test yöneticisi sentezi ve risk uyumu

> Issue: #13 · Sorumlu: test yöneticisi (@lilahoshi)

`tests/test_sepet.py` içindeki 80 testin (75 kara kutu + 5 beyaz kutu ek) 70'i geçmiş, 10'u başarısız olmuştur; bu 10 başarısız test 7 hata raporuna (H-01 – H-06 ve H-08) karşılık gelir. H-07 (`NaN`/`inf` fiyat) ve H-09 (çok satırlı ondalık sepetlerde kayan nokta birikimi) ise otomatik test paketinde yer almayıp keşif testi oturumunda (`kanitlar/kesif_oturumu.txt`) yakalanmıştır.

| Hata | Denklik payı | BVA 2 | BVA 3 ek | KT1 | KT2 | Beyaz kutu ek | Keşif |
|---|---|---|---|---|---|---|---|
| H-01 Kargo indirim sonrasına göre | – | X | X | – | X | – | X |
| H-02 INDIRIM10 tam 200 | – | X | – | – | – | – | X |
| H-03 Fiyat 0 | – | X | – | – | – | – | X |
| H-04 Adet 0 | – | X | – | – | – | – | X |
| H-05 Harf duyarlılığı | X | – | – | – | – | – | X |
| H-06 AttributeError | X | – | – | – | – | – | X |
| H-07 NaN / inf | – | – | – | – | – | – | X |
| H-08 Boşluk kırpma | – | – | – | – | – | X | X |
| H-09 Kayan nokta birikimi | – | – | – | – | – | – | X |

- **Risk tahmini ile gerçekleşen hataların uyumu:** Test öncesi belirlenen 6 ürün riskinin tamamında en az bir hata bulunmuştur: R1 (20) → H-02; R2 (16) → H-01; R3 (12) → H-03, H-04, H-07; R4 (9) → H-05 (ve ilişkili H-08); R5 (8) → H-06; R6 (6) → H-09. En yüksek puanlı iki risk (R1 ve R2) en yüksek önemli hatalara karşılık gelmiştir.
- **Keşif testinin özgün katkısı:** Keşif oturumunda denenen girdilerin bir bölümü kara kutu test durumlarıyla çakışsa da kara kutu ve beyaz kutu testlerinin modellemediği dört alanı ortaya çıkarmıştır: çok satırlı ondalık sepetlerde kayan nokta birikimi (H-09), `NaN`/`inf` ve taşma durumları (H-07), Türkçe noktasız `ı` ile yazılmış `ındirim10` varyantı (H-05) ve kupon başı/sonu boşluk kırpma davranışı (H-08).
- **Bir dahaki sefere:** Kupon yazım varyantlarını (boşluk, harf büyüklüğü, Unicode karakterler), `NaN`/`inf` ve `bool` paylarını kara kutu modeline baştan ekler; eşik testlerini çok satırlı ondalık sepetlerle de yapar; B11 ve B12 gibi belirsizlikler için ürün sahibinden erken karar isterdik.

## 7.3 Yapay zekâ kullanım beyanı

Bu çalışmada yapay zekâ araçları (Claude Code / Anthropic ve Gemini) şu işlerde kullanılmıştır: (a) kara kutu test durumu tablolarından (TD-01 – TD-75) pytest test kodunun üretilmesi ve ek beyaz kutu testlerinin yazılması, (b) keşif testinde denenen girdilerin betiklerinin hazırlanması ve çalıştırılması, (c) doküman taslaklarının (risk analizi, kullanıcı hikâyesi, keşif testi, hata raporları, değerlendirme ve savunma notları) düzenlenmesi, (d) rapor derleme ve teslim paketi betiklerinin hazırlanması ve (e) bölümler arası tutarlılık kontrolü (TD numaraları, sayılar, izlenebilirlik). Tasarım kararları (denklik payları, sınır değerler, karar tabloları, varsayımlar ve risk puanları) grup üyeleri tarafından sunumda ve savunmada açıklanacaktır.
