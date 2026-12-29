# Kara kutu hazırlık notları (sunum, canlı görev, savunma)

> Issue: #18 · Sorumlu: kara kutu (@TedT002)
>
> Bu dosya rapor.pdf'e girmez; 4. haftadaki 15 dakikalık sunum ve savunma için hazırlık notudur. Bütün TD, TK ve kural numaraları [01_test_esasi.md](01_test_esasi.md) ve [02_kara_kutu.md](02_kara_kutu.md) ile aynıdır. Savunmada her soru her üyeye sorulabileceği için grubun diğer üyeleri de okumalıdır.

---

## 1. Sunum notları: kara kutu bölümü (yaklaşık 2 dakika)

Yönerge: "Her üye kendi sorumluluk alanını sunar: kullandığı teknikler, bulduğu hatalar, işe yaramayan yaklaşımlar." Sunumun toplamı 6 dakika olduğu için kişi başı yaklaşık 2 dakika düşer.

| Süre | Söylenecek | Gösterilecek |
|---|---|---|
| 0:00–0:20 | Test esası G1–G5'ten 18 test koşulu çıkardık; kodu okumadan, yalnızca gereksinimden tasarladık. 11 belirsizlik için varsayım yazdık (ör. `indirim10` hata verir). | 1.3 test koşulları tablosu |
| 0:20–0:50 | Denklik payları: 7 girdi için 29 pay. Geçerli paylar birleştirildi, geçersiz paylar tek tek denendi (hata maskelemeyi önlemek için). Kapsama 29/29. | 2.1.1 pay tablosu |
| 0:50–1:20 | BVA: fiyat, adet ve dört ara toplam eşiği (100/200/300/500), adım 0,01 TL. 2 değerli 18, 3 değerli 35 değer. 3 değerlinin farkı: `adet == 100` gibi tek noktayı kontrol eden hatayı yalnızca 101 yakalar. | 2.2.1 sınır tablosu, 2.2.3 örnek |
| 1:20–1:50 | İki karar tablosu: kupon (20 sütun → 8 kural) ve kargo (12 sütun, 3 olanaksız → 4 kural). Kargo kuralı "indirim öncesi ara toplam" riskli olduğu için birleştirilen 9 sütunun hepsini test ettik. | 2.4 tam ve sadeleştirilmiş tablo |
| 1:50–2:00 | Bulunan hatalar ve işe yaramayan yaklaşımlar (testler çalıştırıldıktan sonra doldurulacak, bkz. 7.2.1). | 7.2.1 tablosu |

Son satır #8 testleri çalıştırıldıktan sonra güncellenmelidir: hangi teknik hangi hatayı buldu, hangi teknik hiçbir şey bulmadı.

---

## 2. Canlı görev hazırlığı

Yönerge: "Öğretim elemanı sistemin bir gereksinimini o anda değiştirir (örneğin bir sınırı ya da bir kuralı). Seçilen üye hangi test koşullarının ve test durumlarının değişeceğini, hangi yeni sınır değerlerinin gerekeceğini anlatır." Süre 4 dakika, 10 puan.

### 2.1 Her değişiklikte izlenecek 6 adım

1. Gereksinim: Değişiklik hangi G'yi etkiliyor? Başka bir G'ye dolaylı etkisi var mı (ör. kupon eşiği değişince KT2'deki indirim kuponu sütunları)?
2. Test koşulu: Hangi TK'nin metni değişir? Yeni TK gerekir mi? (1.3 tablosu)
3. Denklik payları: Pay sınırı kayar mı, yeni pay doğar mı, bir pay geçerliden geçersize (veya tersi) geçer mi?
4. Sınır değerleri: Eski sınır değerleri ne olur, yeni 2 değerli ve 3 değerli değerler neler?
5. Karar tablosu: Koşulun değer kümesi veya aralıkları değişir mi? Tam tablonun sütun sayısı ve sadeleştirme değişir mi?
6. Test durumları: Hangi TD'nin beklenen sonucu değişir, hangisi gereksiz kalır, hangi yeni TD eklenir? İzlenebilirlik tablosu (1.4) güncellenir.

Kısa kural: Bir eşik değiştiğinde beklenen sonucu değişen TD'ler genellikle eski eşiğin hemen üstündeki (veya tam üzerindeki) BVA test durumlarıdır. Bir tutar veya oran değiştiğinde ise yapı aynı kalır, yalnızca o kuralın işlediği bütün TD'lerin beklenen sonucu değişir.

Aşağıdaki bütün beklenen sonuçlar, değiştirilmiş gereksinime göre ayrıca hesaplanarak doğrulanmıştır.

### 2.2 Senaryolar

#### S1. INDIRIM10 eşiği 200 TL → 250 TL

- Etkilenen: G3, TK-09 ("sınır 250"), DP-T2/T3 sınırı 200'den 250'ye kayar: 100–249,99 ve 250–299,99.
- KT1: C2'deki 200 sınırı 250'ye kayar, çünkü 200 yalnızca INDIRIM10'dan geliyordu. Aralıklar yine 4'tür (< 100, 100–249,99, 250–299,99, ≥ 300), tam tablo 20 sütun kalır. Sadeleştirmede KT1-K3 "< 250", KT1-K4 "≥ 250" olur; kural sayısı yine 8.
- Beklenen sonucu değişen TD'ler: TD-43 219.90 → 239.90, TD-44 219.91 → 239.91 (200 artık indirim için yetmez).
- Eski TD-41 – TD-44 artık sınır testi değil, "indirim yok" payının temsilcisi olur.
- TD-02 (ara 250) değişmez ama artık tam sınır değerindedir.
- Yeni BVA (kupon `"INDIRIM10"`, `[(X, 1)]`):

| Ara toplam | 2 değerli | Beklenen |
|---|---|---|
| 249,98 | H | 289.88 |
| 249,99 | E | 289.89 |
| 250,00 | E | 264.90 |
| 250,01 | H | 264.91 |

#### S2. Ücretsiz kargo eşiği 500 TL → 400 TL

- Etkilenen: G4, TK-15 ve TK-16 ("sınır 400"), DP-T4/T5 sınırı 400'e kayar.
- KT2: C1 "indirim öncesi ara ≥ 400" olur. Tablo yapısı aynı kalır (12 sütun, 3 olanaksız, 4 kural).
- Beklenen sonucu değişen TD'ler (ara 400–499,99 aralığındakiler artık kargo ödemez):

| TD | Eski | Yeni |
|---|---|---|
| TD-49 | 539.88 | 499.98 |
| TD-50 | 539.89 | 499.99 |
| TD-53 | 489.88 | 449.98 |
| TD-54 | 489.89 | 449.99 |
| TD-62 | 389.90 | 350.00 |
| TD-71 | 471.90 | 432.00 |
| TD-72 | 469.90 | 430.00 |

- Yeni BVA (`[(X, 1)]`):

| Ara toplam | 2 değerli | Kuponsuz | INDIRIM10 ile |
|---|---|---|---|
| 399,98 | H | 439.88 | 399.88 |
| 399,99 | E | 439.89 | 399.89 |
| 400,00 | E | 400.00 | 360.00 |
| 400,01 | H | 400.01 | 360.01 |

#### S3. Kargo indirimden sonraki tutara göre belirlensin

- Etkilenen: G4, TK-16 tersine döner. KT2'nin C1 koşulu "indirim sonrası tutar ≥ 500" olur.
- KT2: Eskiden birleştirilen S3 sütunu (indirim öncesi ≥ 500, kupon indirimli) artık ayrılır, çünkü indirim tutarı 500'ün altına düşürürse kargo 39,90 olur. KT2-K1 artık "kupon indirimli değil" ile sınırlanır; indirim kuponu için ayrı kural gerekir.
- Beklenen sonucu değişen TD'ler: TD-55 450.00 → 489.90, TD-56 450.01 → 489.91, TD-66 450.00 → 489.90, TD-67 470.00 → 509.90.
- Yeni sınır, indirim sonrası 500'dür. 50TL ile ara toplamda 550'ye karşılık gelir:

| Ara toplam (50TL) | İndirim sonrası | 2 değerli | Beklenen |
|---|---|---|---|
| 549,98 | 499,98 | H | 539.88 |
| 549,99 | 499,99 | E | 539.89 |
| 550,00 | 500,00 | E | 500.00 |
| 550,01 | 500,01 | H | 500.01 |

- INDIRIM10 ile sınır 555,555… TL'dir, kuruşa denk gelmez. 555,55'te tutar 539,895 çıkar, yani yarım durum (B11). Bu yüzden sınır testi için 50TL tercih edilir. INDIRIM10 için 555,56 → 500.00 (kargo 0) kullanılabilir.

#### S4. Adet üst sınırı 99 → 50

- Etkilenen: G1, TK-05 ("sınırlar 1 ve 50"), DP-A1 1–50, DP-A3 > 50.
- Beklenen sonucu değişen TD'ler: TD-33 (98) ve TD-34 (99) 137.90 / 138.90 → VE.
- TD-35 (100), TD-36 (101) ve TD-16 (150) VE kalır, ama artık sınır testi değil, geçersiz pay temsilcisidir.
- Yeni BVA (fiyat 1.0, kuponsuz):

| Adet | 2 değerli | Beklenen |
|---|---|---|
| 49 | H | 88.90 |
| 50 | E | 89.90 |
| 51 | E | VE |
| 52 | H | VE |

#### S5. Kuponlar büyük/küçük harfe duyarsız olsun

- Etkilenen: G3, TK-13 tersine döner. DP-K6 geçersizden geçerliye geçer ("aynı kuponun farklı yazımı"). B1 varsayımı ortadan kalkar.
- Beklenen sonucu değişen TD: TD-20 (`"indirim10"`, ara 150) VE → 189.90 (kupon geçerli ama ara < 200, yok sayılır).
- Eklenmesi önerilen TD'ler:

| Girdi | Beklenen |
|---|---|
| `[(250.0, 1)]`, `"indirim10"` | 264.90 |
| `[(400.0, 1)]`, `"50tl"` | 389.90 |
| `[(150.0, 1)]`, `"Kargobedava"` | 150.00 |
| `[(150.0, 1)]`, `" INDIRIM10"` (başta boşluk) | VE (harf duyarsızlık boşluğu kapsamaz; yeni bir belirsizlik olarak yazılır) |

#### S6. Kargo ücreti 39,90 TL → 49,90 TL

- Etkilenen: G4, TK-15 metni. Pay, sınır ve karar tablosu yapısı değişmez, çünkü yeni eşik yok.
- Beklenen sonucu değişen TD'ler: kargo ödenen her TD, toplam 39 test durumu. Her birinde sonuç 10 TL artar (ör. TD-01 139.90 → 149.90, TD-27 39.91 → 49.91).
- Değişmeyenler: VE bekleyenler, ara ≥ 500 olanlar ve KARGOBEDAVA'nın uygulandığı TD'ler (TD-04, TD-06, TD-39, TD-40, TD-51, TD-52, TD-55, TD-56, TD-64 – TD-68, TD-74).
- Söylenecek: "Bu değişiklik test tasarımının yapısını değil, yalnızca beklenen sonuçları etkiler."

#### S7. INDIRIM10 oranı %10 → %15

- Etkilenen: G3, TK-09 metni. Yapı değişmez.
- Beklenen sonucu değişen TD'ler: INDIRIM10'un uygulandığı 10 TD.

| TD | Eski | Yeni |
|---|---|---|
| TD-02 | 264.90 | 252.40 |
| TD-43 | 219.90 | 209.90 |
| TD-44 | 219.91 | 209.91 |
| TD-53 | 489.88 | 464.88 |
| TD-54 | 489.89 | 464.89 |
| TD-55 | 450.00 | 425.00 |
| TD-56 | 450.01 | 425.01 |
| TD-60 | 282.90 | 269.40 |
| TD-66 | 450.00 | 425.00 |
| TD-71 | 471.90 | 447.90 |

#### S8. 50TL kuponunun minimumu 300 TL → 250 TL

- Etkilenen: G3, TK-10 ("sınır 250"), DP-T3/T4 sınırı 300'den 250'ye kayar: 200–249,99 ve 250–499,99.
- KT1: C2'deki 300 sınırı 250'ye kayar, çünkü 300 yalnızca 50TL'den geliyordu. Tam tablo 20 sütun, kural sayısı 8 kalır; KT1-K5 "< 250", KT1-K6 "≥ 250" olur.
- Beklenen sonucu değişen TD'ler: TD-45 339.88 → 289.88, TD-46 339.89 → 289.89, TD-61 (ara 250) 289.90 → 239.90.
- Yeni BVA (kupon `"50TL"`):

| Ara toplam | 2 değerli | Beklenen |
|---|---|---|
| 249,98 | H | 289.88 |
| 249,99 | E | 289.89 |
| 250,00 | E | 239.90 |
| 250,01 | H | 239.91 |

#### S9. "En az 200" → "200'ün üzerinde" (INDIRIM10)

Bu senaryo 2 ve 3 değerli BVA farkını göstermek için iyi bir örnektir: sınır değer kayar.

- Etkilenen: G3, TK-09. Sınır değerler 199,99 / 200,00'dan 200,00 / 200,01'e kayar. 200,00 artık geçersiz tarafın (indirim yok) en büyük değeridir.
- Beklenen sonucu değişen TD: yalnızca TD-43 (tam 200,00) 219.90 → 239.90.
- Aynı değişiklik başka bir eşiğe yapılırsa yalnızca o eşiğin tam sınır TD'si değişir: 50TL → TD-47 (289.90 → 339.90), KARGOBEDAVA → TD-39, kargo → ara toplamı tam 500 olan TD-51, TD-55 ve TD-66.
- Yeni BVA:

| Ara toplam | 2 değerli | 3 değerli | Beklenen |
|---|---|---|---|
| 199,99 | | E | 239.89 |
| 200,00 | E | E | 239.90 |
| 200,01 | E | E | 219.91 |
| 200,02 | | E | 219.92 |

#### S10. Birim fiyata üst sınır gelsin: en fazla 10.000 TL

- Etkilenen: G1, TK-03 ("0 < fiyat ≤ 10.000"). B4 varsayımı ortadan kalkar. Yeni geçersiz pay DP-F4: fiyat > 10.000.
- Mevcut TD'lerden hiçbiri değişmez, çünkü hiçbirinde fiyat 10.000'i geçmiyor.
- Yeni BVA (adet 1, kuponsuz):

| Fiyat | 2 değerli | Beklenen |
|---|---|---|
| 9.999,99 | H | 9999.99 |
| 10.000,00 | E | 10000.00 |
| 10.000,01 | E | VE |
| 10.000,02 | H | VE |

- DP kapsama 30 paya çıkar. DP-F4 için ayrıca bir temsilci gerekir (ör. 25.000 → VE).

#### S11. Yeni kupon: INDIRIM20, ara toplam en az 400 TL ise %20 indirim

- Etkilenen: G3, yeni test koşulu TK-19. Yeni geçerli pay DP-K9.
- Dikkat: TD-19'daki geçersiz kupon temsilcisi `"INDIRIM20"` artık geçerli bir kupondur. TD-19 VE → 189.90 olur, yani TD-19 artık DP-K5'i temsil etmez. DP-K5 için yeni temsilci seçilmeli (ör. `"INDIRIM30"`).
- KT1: C1 6 değerli olur, tam tablo 6 × 5 = 30 sütun (400 sınırı yeni aralık getirir). Sadeleştirilmiş tabloya INDIRIM20 için 2 kural eklenir (< 400, ≥ 400); kural sayısı 10 olur.
- KT2: "İndirim kuponu" değeri INDIRIM20'yi de kapsar. Eklenecek TD: `[(500.0, 1)]`, `"INDIRIM20"` → 400.00 (indirim öncesi 500, kargo 0).
- Yeni BVA (kupon `"INDIRIM20"`):

| Ara toplam | 2 değerli | Beklenen |
|---|---|---|
| 399,98 | H | 439.88 |
| 399,99 | E | 439.89 |
| 400,00 | E | 359.90 |
| 400,01 | H | 359.91 |

#### S12. KARGOBEDAVA minimumu 100 TL → 150 TL

- Etkilenen: G3, TK-11 ("sınır 150"). KT1'de KARGOBEDAVA için 150 sınırı, KT2'de C3 "ara ≥ 150" olur.
- Beklenen sonucu değişen TD'ler: TD-04 (ara 110) 110.00 → 149.90, TD-39 (100,00) 100.00 → 139.90, TD-40 (100,01) 100.01 → 139.91.
- TD-64 (ara 150) değişmez ama artık tam sınır değerindedir.
- Yeni BVA (kupon `"KARGOBEDAVA"`):

| Ara toplam | 2 değerli | Beklenen |
|---|---|---|
| 149,98 | H | 189.88 |
| 149,99 | E | 189.89 |
| 150,00 | E | 150.00 |
| 150,01 | H | 150.01 |

---

## 3. Olası savunma soruları (kara kutu)

Soru-cevap 5 dakika ve 20 puan. Sorular kişinin kendi bölümü dışından da gelebilir.

1. Test koşulu ile test durumu arasındaki fark nedir?
   Test koşulu neyin test edileceğidir (TK-09: INDIRIM10 200 ve üzerinde %10 indirim yapar). Test durumu ise bunun somut girdi ve beklenen sonuçla yazılmış hâlidir (TD-43: `[(200.00, 1)]`, `"INDIRIM10"` → 219.90).

2. Neden kodu okumadan test tasarladınız?
   Kara kutu tekniklerinde test esası gereksinimdir. Kodu okuyup test yazsaydık beklenen sonucu koddan alma riski olurdu; yönerge de "beklenen sonucu kod değil gereksinim belirler" diyor. Kodu okumak beyaz kutu bölümünün (dal kapsaması) işi.

3. Geçersiz payları neden tek tek denediniz?
   İki geçersiz değer aynı testte olursa sistem ilkini yakalayıp `ValueError` fırlatır ve ikincinin hiç kontrol edilip edilmediğini göremeyiz (hata maskeleme). Geçerli paylar ise birlikte denenebilir, çünkü geçerli bir değer diğerini gizlemez.

4. Ara toplam bir parametre değil; neden paylara ayırdınız?
   Kupon ve kargo davranışı ara toplamın hangi aralıkta olduğuna göre değişiyor (100, 200, 300, 500). Bunlar sistemin farklı davrandığı bölgeler, yani tanım gereği denklik payları. Ara toplamı fiyat ve adetle dolaylı olarak kontrol ediyoruz.

5. Neden `indirim10` için ayrı bir pay açtınız? Zaten listede olmayan bir kupon değil mi?
   Mantıken DP-K5'in bir alt durumu. Ama G3 harf duyarlılığını özellikle vurguluyor ve bu, geliştiricinin hata yapma ihtimalinin yüksek olduğu bir nokta. Ayrı pay yapınca ayrıca test edilmesini garanti ettik.

6. BVA'da adımı neden 0,01 seçtiniz?
   Para tutarlarında en küçük anlamlı birim 1 kuruş. Daha küçük adım (0,001) gerçekçi bir sepet tutarı değil; daha büyük adım (1 TL) ise 199,50 gibi değerleri atlar, yani `>=` ile `>` farkını yakalayamaz.

7. 2 değerli ve 3 değerli BVA arasındaki fark nedir? Hangisini neden kullandınız?
   2 değerli BVA her sınırda sınırın iki yanından birer değer dener (99 ve 100). 3 değerli BVA sınır değerin öbür komşusunu da ekler (98, 99, 100, 101). `adet == 100 ise hata` gibi yalnızca tek noktayı kontrol eden hatalı bir koşulu 2 değerli BVA kaçırır, 3 değerlinin 101 değeri yakalar. İkisini de çıkardık (yönerge istiyor). Maliyet 18'e karşı 35 değer.

8. Birim fiyatın üst sınırını neden test etmediniz?
   Gereksinimde üst sınır yok (B4). Olmayan bir sınırı BVA ile test edemeyiz. Çok büyük fiyatlar keşif testine bırakıldı.

9. Karar tablosu 1'de kuponu neden tek bir çok değerli koşul yaptınız?
   Aynı anda tek kupon girilebiliyor. Her kupon için ayrı evet/hayır koşulu açsaydık, birden fazla kuponun aynı anda "evet" olduğu çok sayıda olanaksız sütun çıkardı. Genişletilmiş girdili koşul tabloyu küçültüyor.

10. Sadeleştirmede sütunları neye göre birleştirdiniz?
    Eylemleri aynı olan ve yalnızca tek bir koşulda farklılaşan sütunlar birleştirilir; o koşul o kural için önemsizdir ("–"). Örnek: Geçersiz kupon dört aralığın hepsinde `ValueError` verir, ara toplam önemsizdir, 4 sütun tek kural olur.

11. Karar tablosu 2'de neden olanaksız sütun var?
    Ara toplam 500 veya üzerindeyse 100'den küçük olamaz. Bu yüzden "C1 = E ve C3 = H" kombinasyonu (S2, S4, S6) gerçekleşemez ve tablodan çıkarılır.

12. Sadeleştirilmiş tablo 4 kural iken neden 11 test yazdınız?
    Birleştirme "bu sütunların sonucu aynı olmalı" varsayımına dayanıyor. Hatalı kod tam da bu varsayımı bozabilir; örneğin kargoyu indirim sonrası tutara göre hesaplarsa S3 sütunu (TD-66, TD-67) farklı sonuç verir. G4 en riskli kural olduğu için uygulanabilir 9 sütunun hepsini test ettik.

13. G4'teki "indirimden önceki ara toplam" kuralını nasıl test ettiniz?
    Üç yerden: BVA'da 500 eşiğini INDIRIM10 ile denedik (TD-53 – TD-56), KT2'de S3 sütununu iki kuponla test ettik (TD-66, TD-67), indirim öncesi 500'ün altındaki indirimli sepetleri de denedik (TD-71, TD-72).

14. Kara kutu kapsamanız %100. Bu, hata kalmadığı anlamına mı gelir?
    Hayır. %100, seçtiğimiz modeldeki her pay, sınır ve kuralın en az bir kez denendiğini gösterir. Modelde olmayan durumlar (`2.0` adet, `True`, `nan`, tuple yerine liste) test edilmemiş olabilir. Yönerge de bazı hataların tek bir teknikle bulunamayacağını söylüyor. Bu yüzden keşif testi ve dal kapsaması da var.

15. Denklik paylarında en az kaç test durumu gerekirdi?
    Geçerli paylar birleştirilebildiği için geçerli test sayısının alt sınırı, en çok geçerli paya sahip girdinin pay sayısıdır: ara toplamın 5 geçerli payı var, dört kupon ve iki çıktı payı bu 5 testin içine yerleştirilebilir. Buna her geçersiz pay için bir test eklenir: 14. Kuramsal en az 5 + 14 = 19 test. Biz okunabilirlik için 7 geçerli test yazdık (yuvarlama ve ≥ 500 ayrı testlerde) ve DP-U2'yi iki yönden denedik, toplam 22.

16. Bir test başarısız olursa ne yaparsınız?
    Önce gereksinimi tekrar okuruz: hata kodda mı, yoksa beklenen sonucu yanlış mı hesapladık? Beklenen sonuç doğruysa hata raporu (H-xx) yazılır ve hatayı bulan teknik (ör. "3 değerli BVA, TD-44") belirtilir. Başarısız test silinmez, hata kanıtıdır.
