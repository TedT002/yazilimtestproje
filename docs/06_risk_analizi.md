# 6. Risk analizi

> Issue: #3 · Sorumlu: test yöneticisi

Bu analiz test yürütmeden önce, yalnızca G1–G5 gereksinimlerine ve [1.2 Belirsizlikler](01_test_esasi.md#12-belirsizlikler-ve-varsayımlar) tablosuna dayanarak yapılan hafta 1 taslağıdır. Risk, "bu tür bir gereksinimin gerçekleştirilirken hatalı yazılma ihtimali ve hatanın kullanıcıya/işletmeye etkisi" olarak değerlendirilmiştir. Sistemin gerçek davranışına bakılarak puan değiştirilmemiştir; gerçekleşen sonuçlarla karşılaştırma 07 değerlendirmesinde yapılacaktır.

Puan ölçeği:
- Olasılık: 1 = çok düşük (bu hata tipi nadiren yapılır), 3 = orta, 5 = çok yüksek (bu hata tipi çok sık yapılır).
- Etki: 1 = önemsiz (tek kuruş, görünmez), 3 = orta (belirli bir müşteri grubu haksız ödeme yapar veya haksız indirim alır), 5 = çok yüksek (çoğu sipariş yanlış ücretlenir, finansal zarar).
- Risk düzeyi = Olasılık × Etki (en çok 25).

## 6.1 Risk tablosu

Riskler düzeyine göre sıralıdır.

| R | Ürün riski | Olasılık (1–5) | Etki (1–5) | Risk düzeyi (O×E) | İlgili test durumları |
|---|---|---|---|---|---|
| R1 | Eşik karşılaştırmalarında `≥` yerine `>` (veya tersi) hatası: 100 (KARGOBEDAVA), 200 (INDIRIM10), 300 (50TL) ve 500 (kargo) eşikleri | 5 | 4 | 20 | TD-37 – TD-52 (16 sınır TD'si), TD-59 – TD-64 (6 karar tablosu TD'si) |
| R2 | Kargonun yanlış tutara göre hesaplanması: eşiğin indirimden önceki yerine indirim sonrası ara toplamla karşılaştırılması | 4 | 4 | 16 | TD-53 – TD-56, TD-65 – TD-72 (12 TD) |
| R3 | Geçersiz girdinin kabul edilmesi: 0 fiyat, 0 veya 100 adet gibi sınır değerler, `NaN`, mantıksal değer, ondalıklı adet | 4 | 3 | 12 | TD-08 – TD-18, TD-25 – TD-36 (23 TD) |
| R4 | Kupon harf duyarlılığı ihlali: `indirim10` veya `Indirim10`'un geçerli kupon gibi kabul edilmesi | 3 | 3 | 9 | TD-19, TD-20 |
| R5 | Geçersiz kuponda (veya metin olmayan kuponda) `ValueError` dışında bir hata fırlatılması ya da hatanın hiç fırlatılmaması | 4 | 2 | 8 | TD-19, TD-21, TD-22, TD-58 |
| R6 | Yuvarlama ve kayan nokta hatası: genel toplamın yanlış yuvarlanması, ondalık toplamlarda eşik sapması | 3 | 2 | 6 | TD-07, TD-44, TD-56 |

Toplam risk düzeyi: 20 + 16 + 12 + 9 + 8 + 6 = 71.

## 6.2 Gerekçeler

R1 — Eşik hatası (O=5, E=4)
- Olasılık 5: Sistemde dört ayrı eşik vardır ve her biri "en az" (≥) diliyle yazılmıştır. Yazılım hatalarında en sık görülen sınır hatası `>=` ile `>` karışıklığıdır; dört yerden birinde yapılma ihtimali en yüksek olandır. Gereksinim metni de "en az" ile "üzeri" kelimelerini karışık kullandığı için yanlış okuma riski vardır (G3 "en az 200 TL", G4 "500 TL veya üzeri").
- Etki 4: Hata yalnızca tam eşik değerinde (ör. ara toplam tam 200,00) görünür; ancak 50, 100, 200 gibi yuvarlak tutarlar gerçek sepetlerde sık rastlanan değerlerdir. Etkilenen müşteri hak ettiği indirimi veya ücretsiz kargoyu alamaz (10–40 TL kayıp), bu da şikâyet ve güven kaybı demektir. Tam 5 verilmedi çünkü etki sınır değerle sınırlıdır.

R2 — Kargo yanlış tutara göre (O=4, E=4)
- Olasılık 4: G4 kuralı sıra dışıdır: normalde kargo ödenen tutara göre hesaplanır, burada indirimden önceki ara toplama göre. Bu beklenmedik kural uygulayıcının "doğal" kodundan farklıdır ve en kolay yapılan hatadır. Ayrıca iki ayrı yerde (kupon ve kargo) aynı ara toplamın kullanılması hata ihtimalini artırır.
- Etki 4: Yalnızca ara toplamı 500–555 TL civarında olan ve indirim kuponu kullanan sepetleri etkiler, ancak bu bölge tam da kuponun işe yaradığı yüksek tutarlı siparişlerdir. Müşteriye 39,90 TL fazla ücret yazılır (ödeme tutarı yanlış). Etki 5 verilmedi çünkü sepetlerin tamamını değil, dar bir aralığı kapsar.

R3 — Geçersiz girdi kabulü (O=4, E=3)
- Olasılık 4: G1 çok sayıda geçersizlik koşulu içerir (boş sepet, çift yapısı, fiyat ≤ 0, adet aralığı, tam sayı, tür kontrolü). Her koşulun ayrı yazılması gerekir; sınırların (0 ve 100) ve Python'a özgü türlerin (`bool` bir `int`'tir, `NaN` hiçbir karşılaştırmayı sağlamaz) gözden kaçma olasılığı yüksektir.
- Etki 3: Sıfır TL'lik veya sıfır adetli bir satır sistem tarafından kabul edilirse bedelsiz/anlamsız sipariş oluşur, ancak finansal etki sınırlıdır ve çoğunlukla ön yüz doğrulamasıyla da engellenir. `NaN` sonucu ise tüm toplamı bozabilir.

R4 — Kupon harf duyarlılığı (O=3, E=3)
- Olasılık 3: Kupon girişlerinde `.upper()` ile normalleştirme yaygın bir "kullanıcı dostu" alışkanlıktır; uygulayıcı bunu yararlı sanıp ekleyebilir. Ancak gereksinim bunu açıkça yasakladığı için kasıtlı bir ihlal beklenmez, bu yüzden en yüksek puan verilmedi.
- Etki 3: Kupon kullanımı daha geniş kabul edilir; kampanya kuralı ihlal edilir ve farklı yazımlarla indirim alınabilir. Doğrudan finansal etki küçüktür, fakat kuralın amacı (kupon kontrolü) zayıflar.

R5 — Geçersiz kuponda yanlış hata türü (O=4, E=2)
- Olasılık 4: G3 ve G0 `ValueError` ister. Metin olmayan kupon (`10`, liste, `False`) gibi türlerde kodun metin işlemlerine (ör. büyük/küçük harf dönüşümü, boşluk kırpma) başvurması sık bir tuzaktır; bu işlemler `AttributeError` veya `TypeError` doğurur. Metin dışı kupon test edilmedikçe fark edilmez.
- Etki 2: Çağıran kod `ValueError` yakalıyorsa beklenmeyen bir istisna ile karşılaşır, ancak hata yine de bir hatadır ve sistem sessizce yanlış hesap yapmaz. Düşük etki.

R6 — Yuvarlama ve kayan nokta (O=3, E=2)
- Olasılık 3: İkili kayan nokta ondalık TL tutarlarını tam gösteremez (0,1 + 0,2 gibi); G5'in "2 ondalık basamağa yuvarlama" kuralı bu yüzden kritiktir. Yuvarlamanın hiç yapılmaması veya erken (ara toplamda) yapılması ihtimali orta düzeydedir. Yarım kuruş durumunda (x,xx5) hangi yöne yuvarlanacağı belirsizdir (B11).
- Etki 2: Sapmalar en fazla 1 kuruş mertebesindedir ve bilinçli şekilde nadir yarım durumlarda ortaya çıkar. Çok satırlı sepetlerde toplanan sapma eşiği geçirip kuponu etkisiz bırakabilir (B20), ancak bu çok nadir bir koşuldur.

## 6.3 Önceliklendirme

### Sıralama

1. R1 — Eşik hataları (20)
2. R2 — Kargonun yanlış tutara göre hesaplanması (16)
3. R3 — Geçersiz girdinin kabulü (12)
4. R4 — Kupon harf duyarlılığı (9)
5. R5 — Hata türü (8)
6. R6 — Yuvarlama (6)

R1 ve R2, birlikte toplam risk düzeyinin 36 / 71 = %51'ini oluşturur ve ikisi de para tutarı eşiklerinden kaynaklanır. Test çabası bu ikisine yoğunlaştırılmıştır.

### Riske göre teknik seçimi

| Risk (düzey) | Seçilen teknik | Neden bu teknik | TD sayısı |
|---|---|---|---|
| R1 (20) | 3 değerli BVA (eşik başına 4 değer: eşiğin 0,02 altı, 0,01 altı, tam eşik, 0,01 üstü) + karar tablosu 1 | Eşik hataları yalnızca sınırın tam üzerinde ve komşularında görünür. 2 değerli BVA, koşulun yanlış tek noktaya (ör. `==`) bağlandığı hataları kaçırabilir; 3 değerli BVA her yönde bir ek komşu verir (bkz. 02, 2.2.3). Bu ek maliyet (2 değerli 18 değer yerine 35 değer) en riskli bölgede kabul edilmiştir. Karar tablosu kuralın kuponla birleşimini kapsar. | 22 |
| R2 (16) | Karar tablosu 2 (9 uygulanabilir sütunun tamamı, birleştirilenler ayrı ayrı) + kargo eşiğinde indirimli 3 değerli BVA | Risk "kupon × tutar" kombinasyonundan doğar: aynı ara toplam kuponsuz ve kuponlu iken farklı kargo sonucu verebilir. Yalnızca 4 sadeleştirilmiş kuralı denemek yetmezdi; indirim kuponu içeren birleştirilmiş sütunlar (S3, S9) özellikle ayrı denenmiştir. | 12 |
| R3 (12) | Denklik payları (her geçersiz pay tek başına) + sınır değerler (0, 1, 99, 100) | Geçersiz payların her biri ayrı denenir ki bir hata diğerini maskelemesin. Sınır değerleri bedeli düşük, hata yakalama gücü yüksek olduğu için eklendi. `NaN`, mantıksal değer gibi model dışı türler keşif testine bırakıldı. | 23 |
| R4 (9) | Denklik payı (DP-K6) + keşif testi | Kupon metni sıralı olmadığı için BVA uygulanmaz. Tek bir payla (`indirim10`) başlanır; farklı yazım varyantları (`Indirim10`, `50tl`, `kargobedava`, boşluk) keşif testinde denenir. | 2 (+ keşif) |
| R5 (8) | Denklik payları (DP-K5, K7, K8) + karar tablosu 1 (geçersiz kupon kuralı) + keşif | Metin olmayan kupon türleri (`10`, liste, `False`, bayt dizisi) kara kutu modelinde yalnızca bir temsilciyle (`10`) yer alır; diğer türler keşif testinde denenir. | 4 (+ keşif) |
| R6 (6) | Denklik payı (çıktı payları DP-O1, O2) + yuvarlamaya denk gelen BVA noktaları | Yuvarlama gereken tutarlar (10,004; 200,01; 500,01) zaten eşik komşuları olduğundan ek test gerekmeden kapsanır. Birikim ve yarım kuruş durumu keşifte denenir. | 3 (+ keşif) |

### Tasarıma yansıması

- Test sayısı riskle orantılıdır: 75 test durumunun 34'ü (R1 ve R2 için 22 + 12) doğrudan en yüksek iki riske ayrılmıştır. R4–R6 için doğrudan test sayısı düşüktür: 8 tekil TD (TD-07, TD-19, TD-20, TD-21, TD-22, TD-44, TD-56, TD-58); bunlardan TD-44 (R1) ve TD-56 (R2) başka risklerin TD'leriyle örtüşür, yani yalnızca 6'sı bu risklere özgüdür. Kalan kapsam keşif testine ve pytest'teki ek varyantlara bırakılmıştır.
- Düşük risk olan R4–R6'nın sayısal olarak az test almasının nedeni, bu risklerin giriş değerleriyle değil model dışındaki varyantlarla (tür, yazım, birikim) ortaya çıkmasıdır. Bu bölgeler keşif testi (04) ve pytest'te parametreli ek varyantlarla kapatılır.
- Risk önceliği yürütme sırasına değil, test tasarım yoğunluğuna yansımıştır: pytest testleri dosya sırasıyla çalışır, riske göre sıralanmaz; R1 ve R2'ye daha çok ve daha derin (3 değerli BVA, tam karar tablosu) test ayrılmıştır.
- Risk analizi test sonuçlarından sonra güncellenecektir: bulunan hatalar hangi riske denk geldi, hangi riskin puanı hatalı kaldı sorusu 07 değerlendirmesinde yanıtlanacaktır.
