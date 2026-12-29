# Sunum planı (15 dakika)

Grup F, Sistem 6: Sepet ve kupon (`sepet_toplami`). Bu dosya rapora girmez; 4. haftadaki sunum için çalışma notudur.

## 1. Akış ve süre dağılımı

| Bölüm | Süre | Kim | İçerik |
|---|---|---|---|
| Sunum | 6 dk | Her üye 2 dk | Kara kutu (2 dk), beyaz kutu ve otomasyon (2 dk), test yöneticisi (2 dk) |
| Canlı görev | 4 dk | Seçilen üye | Öğretim elemanı bir gereksinimi değiştirir; etkilenen TK, TD ve yeni sınır değerleri anlatılır |
| Soru-cevap | 5 dk | Her üyeye en az bir soru | Soru kendi bölümü dışından da gelebilir |

Kural: Her üye hem kendi bölümünü hem de diğer ikisinin ana sayılarını bilir. Geçişlerde bir önceki konuşmacı "şimdi X'e geçiyorum" der, süre kaybı olmaz.

Ortak sayılar (hepsi raporla uyumludur):
- Test esası: 17 gereksinim alt maddesi (G0, G1a–d, G2, G3a–g, G4a–b, G5a–b), 18 test koşulu (TK-01 – TK-18), 22 belirsizlik (B1–B22).
- Kara kutu: 75 test durumu (TD-01 – TD-75). Denklik payı 29/29; BVA 2 değerli 18/18, 3 değerli 35/35; karar tablosu 1: 20 sütun → 8 kural; karar tablosu 2: 12 sütun, 3 olanaksız, 4 kural (9 uygulanabilir sütun).
- Beyaz kutu: `tests/test_sepet.py` içinde 80 test (75 kara kutu + 5 beyaz kutu ek `TD-B01` – `TD-B05`; `test_ornek.py` ile toplam 86 test). İfade kapsaması 36/36, dal kapsaması 28/28 (%100). Sonuç: 70 geçti, 10 başarısız (`test_ornek.py` dahil 76 geçti, 10 başarısız).
- Hata: 9 hata raporu (H-01 – H-09). 75 kara kutu testi 6 hatayı (9 başarısız test), 80 test 7 hatayı (10 başarısız test: H-01 – H-06 ve H-08) buldu; H-07 (`NaN`/`inf`) ve H-09 (kayan nokta birikimi) yalnızca keşifle bulundu.
- Risk: 6 ürün riski, en yüksek R1 eşik hataları (20), toplam 71.

## 2. Slayt slayt içerik ve konuşmacı notları

Toplam 11 slayt (10 anlatım + 1 yedek). Süre bütçesi: Slayt 1 (15 sn, kara kutu konuşmacısı), 2–4 kara kutu (1 dk 45 sn), 5–7 beyaz kutu (2 dk), 8–10 test yöneticisi (2 dk), Slayt 11 yedek.

### Slayt 1. Sistem ve ekip (0:00–0:15, kara kutu konuşmacısı)

Başlık: Sepet ve kupon: 80 test, 9 hata

- Test nesnesi: `sepet_toplami(urunler, kupon=None)`
- Gereksinimler G1–G5; beklenen sonuç kodun değil gereksinimin sözüdür
- Roller: kara kutu (@TedT002), beyaz kutu ve otomasyon (@elanur-kilic), test yöneticisi (@lilahoshi)

Konuşmacı notu: Tek cümle: "Kodu düzeltmedik, gereksinimlerden test türettik; 75 kara kutu testiyle 6, 80 otomatik testle 7, keşif testiyle toplam 9 hata bulduk." Sonra kara kutuya geç.

### Slayt 2. Kara kutu 1: test esasından denklik paylarına (0:15–0:55)

- G1–G5 → 17 alt madde → 18 test koşulu (izlenebilirlik tablosu 1.4)
- Kodu okumadan 22 belirsizlik ve varsayım (örnek B1: `indirim10` listede olmayan kupondur, ValueError)
- Denklik payları: 7 girdi, 29 pay (15 geçerli, 14 geçersiz), kapsama 29/29
- Geçersiz paylar tek tek denendi (hata maskelemeyi önlemek için)

Konuşmacı notu: Hata maskeleme örneği ver: iki geçersiz değer birlikte verilirse sistem birini yakalayıp diğerini hiç kontrol etmeyebilir.

### Slayt 3. Kara kutu 2: 2 değerli ve 3 değerli BVA (0:55–1:25)

- Sınırlar: fiyat (0), adet (0/1 ve 99/100), ara toplam eşikleri 100, 200, 300, 500 (iki kez: kuponsuz ve INDIRIM10'lu)
- Adım 0,01 TL; 2 değerli 18 değer, 3 değerli 35 değer
- Fark örneği: `adet == 100` hatası 101 ile görünür (02, 2.2.3)
- Sonuç: bu sistemde 3 değerlinin eklediği 17 değer yeni hata bulmadı (TD-56 aynı hatayı yineledi)

Konuşmacı notu: Dürüst ol: "Bu sistemdeki hatalar 2 değerli BVA ile de bulunuyordu; 3 değerli bir sigorta maliyeti oldu." İşe yaramayan yaklaşım olarak bunu söyle.

### Slayt 4. Kara kutu 3: iki karar tablosu (1:25–2:00)

- Tablo 1 (kupon ve indirim): 5 kupon değeri × 4 aralık = 20 sütun → 8 kural
- Tablo 2 (kargo): 12 sütun, 3 olanaksız, 6 sütun birleştirilir → 4 kural
- Birleştirilen 9 sütunun tamamı ayrı test edildi (TD-65 – TD-75) çünkü kargo kuralı riskli
- Karar tablosu 1: 0 başarısız. Karar tablosu 2: TD-66 ve TD-67 (S3 sütunu) kargo hatasını buldu

Konuşmacı notu: Sadeleştirme riski: S1 veya S5 temsilcisi seçilseydi kargo hatası görünmezdi, yalnızca S3 (indirim kuponu ve 500 üstü) görür.

### Slayt 5. Beyaz kutu 1: pytest paketi (2:00–2:35, beyaz kutu konuşmacısı)

- 80 test (`tests/test_sepet.py`): TD-01 – TD-75 birebir kodlandı + 5 ek beyaz kutu testi (TD-B01 – TD-B05)
- `pytest.param(id="TD-xx")` ile her test kimlikli; `pytest -k "TD-43"` veya fonksiyon adıyla seçilerek çalıştırılır
- Beklenen değerler gereksinimden: başarısız teste beklenen değer koda uydurulmadı, `xfail` kullanılmadı
- Sonuç: 70 geçti, 10 başarısız (`test_ornek.py` ile toplam 76 geçti, 10 başarısız)

Konuşmacı notu: `pytest -v` komutunu ve `==` yerine `pytest.approx` kullanmama kararını (G5 yuvarlama kontrolü) vurgula.

### Slayt 6. Beyaz kutu 2: kapsama ölçümü ve yorum (2:35–3:25)

- `coverage run --branch --include=sistemler/sepet.py -m pytest`: ifade 36/36 (%100), dal 28/28 (%100)
- İlk ölçümde (75 kara kutu testi) zaten %100; ayrıca yalnızca geçen 13 testlik alt küme ile bile %100 dal kapsaması elde edildi (`kanitlar/03`, `kanitlar/04`)
- Aynı çalıştırmada 9 kara kutu testi başarısız: %100 kapsama hatasız demek değildir
- Örnek: INDIRIM10 dalının iki yönü de kapsanıyor, ama `>` yerine `>=` olması yalnızca tam 200,00 ile görünür (H-02)
- Ek 5 test (TD-B01 – TD-B05) bileşik koşul alt ifadelerini (`int` fiyat, `bool` fiyat/adet), çok ürünlü döngüyü ve dalsız satır 24'teki `strip()` çağrısını zorladı

Konuşmacı notu: Yönergenin sorusu: "%100 dal kapsaması tüm hataları buldun demek mi?" Cevap: hayır, kendi 13 testlik kanıtımız bunu doğrudan gösteriyor.

### Slayt 7. Beyaz kutu 3: başarısız 10 test ve hata grupları (3:25–4:00)

- Kargo indirim sonrası tutara göre: TD-55, TD-56, TD-66, TD-67 (H-01)
- INDIRIM10 tam 200 TL eşiği: TD-43 (H-02)
- Fiyat 0 kabul (TD-26 → H-03) ve adet 0 kabul (TD-30 → H-04)
- Kupon normalizasyonu: küçük harf kabulü TD-20 (H-05) ve baş/son boşluk kırpma TD-B04 (H-08)
- Metin olmayan kupon `AttributeError`: TD-22 (H-06)

Konuşmacı notu: 10 başarısız otomatik test 7 hata raporuna karşılık gelir; H-07 (`NaN`/`inf`) ve H-09 (kayan nokta birikimi) keşif oturumunda bulundu.

### Slayt 8. Test yöneticisi 1: risk analizi (4:00–4:35, test yöneticisi konuşmacısı)

- 6 ürün riski, olasılık × etki: R1 eşik hatası 20, R2 kargo yanlış tutar 16, R3 geçersiz girdi kabulü 12, R4 harf duyarlılığı 9, R5 yanlış hata türü 8, R6 yuvarlama 6 (toplam 71)
- R1 + R2 = %51 → 34 TD buraya (22 + 12): 3 değerli BVA ve karar tablosu 2
- Analiz test öncesi yazıldı; gerçekleşen hatalarla uyumlu: altı riskin her birinde en az bir hata bulundu (R1: H-02; R2: H-01; R3: H-03, H-04, H-07; R4: H-05; R5: H-06; R6: H-09)

Konuşmacı notu: Riskin tasarıma yansıması: yüksek riskli eşiklere 3 değerli BVA, kombinasyon riskine karar tablosu; düşük riskler keşfe bırakıldı.

### Slayt 9. Test yöneticisi 2: keşif testi ve kullanıcı hikâyesi (4:35–5:10)

- Şartname: kara kutu modelinin dışındaki girdiler (kupon yazımı, NaN/inf, 2.0 ve True adet, çok satırlı ondalık sepet)
- Oturum: 130 deneme, hata tahmini tablosunda 46 girdi
- Yalnızca keşifle bulunanlar: `NaN`/`inf` fiyat (H-07), kayan nokta birikimi (H-09: 1000 × 0,10 + KARGOBEDAVA → 139.9, beklenen 100.0) ve Türkçe noktasız ı (`ındirim10`)
- Kullanıcı hikâyesi: kupon uygulama; INVEST gerekçeli; 6 Given/When/Then kriteri, her biri TD'ye bağlı

Konuşmacı notu: Keşfin değerini kara kutu modelinin eksikliği olarak anlat, "keşif her şeyi buldu" deme (çoğu girdi TD'lerle çakışıyordu).

### Slayt 10. Test yöneticisi 3: hata raporları ve değerlendirme (5:10–6:00)

- 9 hata raporu: önem yüksek (H-01 kargo, H-02 200 TL), orta (H-03 fiyat 0, H-04 adet 0, H-05 harf, H-07 NaN/inf), düşük (H-06, H-08, H-09)
- H-08 (boşluk kırpma) gereksinim sessiz olduğu için düşük önem; B12 varsayımına dayanır
- Teknik katkısı: 2 değerli BVA 4 hata (18 değerle), denklik payı 2 hata, karar tablosu 1 hiçbiri, beyaz kutu ek 1 yeni hata (H-08), keşif 2 özgün hata (H-07, H-09)
- Bir dahaki sefere: kupon yazım varyantı ve NaN/bool paylarını modele baştan alırdık; çok satırlı sepet; 3 değerli BVA'yı seçici kullanırdık

Konuşmacı notu: Süre doluyorsa son iki maddeyi tek cümlede söyle.

### Slayt 11. Yedek: teknik başına başarısız test sayıları

- Denklik payları (TD-01 – TD-22): 2/22 başarısız (`TD-20`, `TD-22`)
- 2 değerli BVA (18 değer): 4/18 başarısız (`TD-26`, `TD-30`, `TD-43`, `TD-55`)
- 3 değerli BVA ek (17 değer): 1/17 başarısız (`TD-56`, H-01 tekrarı)
- Karar tablosu 1 (TD-57 – TD-64): 0/8 başarısız
- Karar tablosu 2 (TD-65 – TD-75): 2/11 başarısız (`TD-66`, `TD-67`)
- Beyaz kutu ek (TD-B01 – TD-B05): 1/5 başarısız (`TD-B04`)
- Toplam `tests/test_sepet.py`: 10/80 başarısız (70 geçti); `tests/test_ornek.py` ile 10/86 başarısız (76 geçti)
- Hata × teknik matrisi (07, 7.2.3) ve H-01 – H-09 özet tablosu — yalnızca soru-cevapta açılır

## 3. Canlı görev (4 dk)

Hazırlık notu kara kutu sorumlusunda: `docs/hazirlik_kara_kutu.md` (6 adım ve 12 hazır senaryo: INDIRIM10 eşiği, kargo eşiği, kargo ücreti, adet sınırı vb.). Buraya yalnızca ekip için kısa çerçeve yazıldı.

Seçilen üye şu sırayı izler (her adım yaklaşık 40 saniye):
1. Gereksinim: Hangi G, başka bir G'ye dolaylı etkisi var mı (örn. eşik değişirse karar tablosundaki sütunlar)?
2. Test koşulu: Hangi TK'nin metni değişir (1.3)?
3. Denklik payı ve BVA: Yeni sınır değerleri (2 ve 3 değerli) ve eski sınır TD'lerinin yeni rolü.
4. Karar tablosu: Koşul aralıkları ve sütun sayısı.
5. Test durumları: Beklenen sonucu değişen TD'ler (genellikle eski eşiğin hemen üstündeki sınır TD'leri) ve izlenebilirlik tablosu.
6. Yürütme: Değişen testler `pytest -k "TD-xx"` ile çalıştırılır; başarısız olurlarsa hata raporu mu, beklenen değer güncellemesi mi karar verilir.

Örnek (S1, INDIRIM10 eşiği 200 → 250): TD-41 – TD-44 yeni değerlerle 249,98 / 249,99 / 250,00 / 250,01 olur; beklenen sonuçlar 289.88 / 289.89 / 264.90 / 264.91; DP-T2/T3 sınırı ve KT1'de C2'nin 200 sınırı 250'ye kayar; tablo 20 sütun ve 8 kural kalır. Risk yönünden: eşik değişikliği R1 kapsamındadır, bu yüzden en yüksek öncelikle yeniden test edilir.

## 4. Kontrol listesi (sunumdan önce)

- Projeyi kökten çalıştır: `pytest -q`: 86 test (80 sepet + 6 örnek), 10 başarısız görmek beklenen sonuçtur; sunumda bunu önceden söyle.
- Hata raporlarındaki bir komutu canlı çalıştırmaya hazır ol (örn. H-02: `[(200.0, 1)]`, `'INDIRIM10'` → 239.9, beklenen 219.9).
- Rapordaki her tabloyu tanıdığını doğrula; soru "raporunuzdaki herhangi bir tablo" olabilir.
- Yapay zekâ kullanım beyanını (07, 7.3) herkes okumuş olmalı ve açıklayabilmeli.
