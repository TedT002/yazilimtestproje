# 1. Test esası ve test koşulları

> Issue: #1, #2 · Sorumlu: test yöneticisi (@lilahoshi) + kara kutu (@TedT002)

## 1.1 Gereksinimler

G1–G5'in tam metni README'de ve ödev yönergesindedir. Aşağıda her gereksinim, tek bir doğrulanabilir ifade içerecek şekilde alt maddelere ayrılmıştır. G0, "tüm geçersiz girdiler için ValueError" genel kuralıdır ve G1'deki her geçersizlik koşuluna eşlik eder. Beklenen sonucu kodun ne yaptığı değil, bu tablodaki maddeler belirler.

| Alt madde | Gereksinim (kısaltılmış) | Doğrulanabilir ifade | İlgili TK |
|---|---|---|---|
| G0 | Tüm geçersiz girdiler | Geçersiz her girdi için `ValueError` fırlatılır; başka bir istisna türü veya sessizce kabul edilen sonuç gereksinime aykırıdır. | TK-01 – TK-06, TK-12, TK-13 |
| G1a | Sepet boş olamaz | Ürün listesi boşsa (veya liste değilse, bkz. B8) `ValueError`; en az bir ürünlü sepet kabul edilir. | TK-01, TK-02 |
| G1b | Ürün (birim fiyat, adet) çiftidir | Her ürün tam olarak iki elemanlı bir `(fiyat, adet)` çiftidir; eksik, fazla eleman veya çift olmayan ürün `ValueError`. | TK-02 |
| G1c | Birim fiyat > 0 | Fiyat sayıdır ve sıfırdan büyüktür; 0, negatif ve sayı olmayan fiyat `ValueError`. | TK-03, TK-04 |
| G1d | Adet 1–99 arasında tam sayı | Adet 1 ≤ adet ≤ 99 aralığında tam sayıdır; 0, negatif, 99'dan büyük, ondalıklı veya sayı olmayan adet `ValueError`. | TK-05, TK-06 |
| G2 | Ara toplam | Ara toplam = Σ (birim fiyat × adet), tüm satırlar üzerinden. | TK-07, TK-08 |
| G3a | Kuponlar harf duyarlıdır | Kupon adı yalnızca listedeki yazımıyla (`INDIRIM10`, `50TL`, `KARGOBEDAVA`) geçerlidir; farklı harf büyüklüğü listede olmayan kupondur. | TK-13 |
| G3b | INDIRIM10 | Ara toplam ≥ 200 TL ise ara toplamın %10'u kadar indirim. | TK-09 |
| G3c | 50TL | Ara toplam ≥ 300 TL ise 50 TL indirim. | TK-10 |
| G3d | KARGOBEDAVA | Ara toplam ≥ 100 TL ise kargo ücretsiz. | TK-11 |
| G3e | Listede olmayan kupon | `ValueError` (boş metin ve metin olmayan değer dahil, bkz. B9). | TK-12 |
| G3f | Minimum sağlanmazsa yok sayılır | Kuponun minimum ara toplamı sağlanmıyorsa hata verilmez, kupon etkisizdir. | TK-09, TK-10, TK-11 |
| G3g | Kupon verilmezse | `None` kuponda indirim ve kargo muafiyeti uygulanmaz. | TK-14 |
| G4a | Kargo eşiği | Ara toplam ≥ 500 TL ise kargo 0 TL, değilse 39,90 TL. | TK-15 |
| G4b | Kargo, indirimden önceki ara toplama göre | Eşik karşılaştırması indirim uygulanmadan önceki ara toplamla yapılır (indirim sonrası tutar eşiğin altına düşse bile kargo 0 kalır). | TK-16 |
| G5a | Genel toplam formülü | Genel toplam = ara toplam − indirim + kargo. | TK-17 |
| G5b | Yuvarlama | Sonuç 2 ondalık basamağa yuvarlanır (yarım durum için bkz. B11). | TK-18 |

## 1.2 Belirsizlikler ve varsayımlar

Aşağıdaki varsayımlar kara kutu test tasarımında (Bileşen 2) beklenen sonuçları belirlemek için kullanılmıştır. Test yöneticisi (#1) bu listeyi gözden geçirmiş ve B12 – B22 ile genişletmiştir.

| No | Belirsizlik | Varsayımımız | Etkilenen test durumları |
|---|---|---|---|
| B1 | G3 "kuponlar büyük/küçük harfe duyarlıdır" diyor ama `indirim10` gibi farklı yazılmış bir kuponun hata mı vereceği, yok mu sayılacağı açık değil. | Harf duyarlılığı, `indirim10`'un listedeki `INDIRIM10` ile aynı kupon sayılmadığı anlamına gelir. Bu durumda listede olmayan kupondur ve `ValueError` fırlatılır. | TD-20 |
| B2 | G1 "adet bir tam sayıdır" diyor; `2.0` gibi değeri tam olan ondalıklı sayı veya `True` gibi mantıksal değer kabul edilir mi? | Adet Python `int` tipinde olmalıdır; `2.5` kesin geçersizdir. `2.0` ve `True` belirsiz kaldığı için kara kutu modeline alınmadı, keşif testine bırakıldı. | TD-17 |
| B3 | G1 fiyatın türünü belirtmiyor; `100` gibi tam sayı fiyat geçerli mi? | Sıfırdan büyük her sayı (tam veya ondalıklı) geçerli fiyattır; metin veya `None` geçersizdir. | TD-14 |
| B4 | Birim fiyat için üst sınır verilmemiş. | Üst sınır yoktur; sınır değer analizi yalnızca alt sınıra (0) uygulanır. | TD-25 – TD-28 |
| B5 | Fiyatın kaç ondalık basamak alabileceği ve ara toplamın ne zaman yuvarlanacağı belirtilmemiş. | Kuruş altı fiyatlar (`10.004`) geçerlidir. Ara toplam ve indirim yuvarlanmadan hesaplanır, eşik karşılaştırmaları yuvarlanmamış ara toplamla yapılır, yalnızca genel toplam 2 ondalığa yuvarlanır (G5). BVA'da para tutarları için adım 0,01 TL (1 kuruş) alınmıştır. | TD-07, TD-25 – TD-28, TD-37 – TD-56 |
| B6 | %10 indirimin neye uygulandığı açık değil (ara toplam mı, ara toplam + kargo mu?). | %10 indirim ara toplam üzerinden hesaplanır; kargo indirime girmez. G5'teki formül (ara toplam − indirim + kargo) bunu destekler. | TD-02, TD-43, TD-44, TD-53 – TD-56, TD-60, TD-66, TD-71 |
| B7 | 1–99 adet sınırı her ürün satırı için mi, sepetin toplam adedi için mi? | Her ürün satırı için ayrı ayrı uygulanır; sepetteki toplam adet için sınır yoktur. | TD-29 – TD-36 |
| B8 | Sepetin liste olmaması veya bir ürünün `(fiyat, adet)` çifti olmaması durumunda ne olacağı yazmıyor. | "Tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır" kuralı gereği `ValueError` fırlatılır. Ürünün tuple yerine liste (`[50.0, 2]`) olarak verilmesi belirsizdir, kapsam dışı bırakıldı. | TD-09 – TD-12 |
| B9 | Boş metin (`""`) kupon, kupon yok (`None`) gibi mi davranır? | Hayır. `None` kupon verilmediği anlamına gelir; `""` listede olmayan bir metindir, `ValueError` fırlatılır. Metin olmayan kupon (`10`) da aynı şekilde geçersizdir. | TD-21, TD-22 |
| B10 | Ara toplam 500 TL veya üzerindeyken KARGOBEDAVA kullanılırsa ne olur? | Kupon geçerlidir ve hata vermez; kargo zaten 0 olduğu için ek etkisi yoktur. | TD-68 |
| B11 | "2 ondalık basamağa yuvarlanır" ifadesi yarım durumda (ör. x,xx5) hangi yöne yuvarlanacağını belirtmiyor. | Test değerleri, beklenen sonuç yarım duruma denk gelmeyecek şekilde seçildi; böylece yuvarlama yöntemi farkı beklenen sonucu değiştirmez. | TD-07, TD-44, TD-56 |
| B12 | Kuponun başında veya sonunda boşluk (`" INDIRIM10 "`) kabul edilir mi? G3 kupon adlarının harf duyarlı olduğunu söylüyor, boşluk için bir şey söylemiyor. | Gereksinim kupon adını listedeki yazımıyla tanımlar; boşluklu metin listede olmayan bir metindir ve `ValueError` fırlatılır. Sistem boşlukları kırpıp kuponu kabul ettiği için bu varsayıma aykırılık H-08 olarak raporlandı (düşük önem). Boşluk kırpmanın istenip istenmediği gereksinimde yazılmadığından ürün sahibine açık soru olarak bırakıldı (04, açık sorular). Kara kutu modeline alınmadı. | Keşif testi (04, A-oturumu); TD-B04 |
| B13 | Birim fiyat olarak `NaN` veya sonsuz (`inf`) verilirse ne olur? G1 yalnızca "0'dan büyük" diyor. | `NaN` hiçbir sayıdan büyük olmadığı için "0'dan büyük" koşulunu sağlamaz, geçersizdir (`ValueError`). `inf` teknik olarak 0'dan büyüktür, ancak anlamlı bir fiyat değildir; sonlu olmayan fiyat da geçersiz kabul edilir (`ValueError`). `NaN` için bu hüküm gereksinimden doğrudan çıkar, `inf` için bir varsayımdır. | Keşif testi (04, B-oturumu) |
| B14 | Aynı anda birden fazla kupon verilebilir mi? | Hayır. G3 sepete tek bir kupon uygulanan bir model tanımlar ve fonksiyon imzası tek bir `kupon` değeri alır; iki kuponun birleşimi (ör. INDIRIM10 + KARGOBEDAVA) bu sistemde ifade edilemez ve test edilemez. Kupon olarak liste/demet verilirse bu metin olmayan kupondur ve B9'a göre `ValueError`'dur. Karar tablosu 1'deki tek değerli kupon koşulu (C1) bu varsayımla tutarlıdır. | TD-22 (metin olmayan kupon), 04 A-oturumu |
| B15 | İndirim ara toplamdan büyük olabilir mi (toplam negatif olur mu)? | Olamaz. INDIRIM10 ara toplamın %10'udur, yani her zaman ara toplamdan küçüktür. 50TL yalnızca ara toplam ≥ 300 iken uygulanır, bu yüzden 50 TL indirim hiçbir zaman ara toplamı aşamaz (en kötü durumda 300 − 50 = 250 kalır). Dolayısıyla indirimli ara toplam her zaman pozitiftir. Bu bir test oracle'ı olarak kullanılır: indirimli tutar ara toplamı aşıyor veya negatifse sistem hatalıdır. | Tüm indirimli TD'ler (TD-02, TD-03, TD-43 – TD-48, TD-53 – TD-56, TD-60, TD-62, TD-66, TD-67, TD-71, TD-72) |
| B16 | Genel toplam negatif veya sıfır olabilir mi? | Olamaz. Ara toplam > 0, indirim < ara toplam (B15), kargo ≥ 0 olduğundan genel toplam her zaman 0'dan büyüktür. En küçük olası sonuç 0,01 TL fiyatlı tek ürünle 39,91 TL'dir. Sıfır veya negatif sonuç gözlenirse bu doğrudan bir hata göstergesidir. | TD-27 (en küçük geçerli tutar: 39.91) |
| B17 | B2'nin devamı: adet olarak `2.0` (değeri tam olan ondalıklı sayı) ve `True`/`False` (mantıksal değer) için kesin varsayım. | Adet Python `int` türünde bir tam sayı olmalıdır. `2.0` türü `float` olduğu için geçersizdir (`ValueError`). `True`/`False` Python'da `int` alt sınıfıdır ancak "1 adet" anlamında bir miktar değildir; mantıksal değer geçersizdir (`ValueError`). Aynı kural fiyat için de geçerlidir: `True` fiyat olarak kabul edilmez. Kara kutu modeli dışında kaldığı için keşif testinde denenir. | Keşif testi (04, C-oturumu); TD-17 yakın ama farklı |
| B18 | Ürün olarak tuple yerine liste (`[50.0, 2]`) veya tuple alt sınıfı (`namedtuple`), sepet olarak tuple verilebilir mi? (B8'in genişletmesi) | G1 imzası `list[tuple[float, int]]` ve "(birim fiyat, adet) çifti" der. Sepet bir liste olmalıdır; tuple sepet geçersizdir (`ValueError`). Ürün tuple olmalıdır; liste ürün geçersizdir (`ValueError`). `namedtuple` gibi tuple alt sınıfı hâlâ bir tuple ve iki elemanlı çifttir, kabul edilir. | Keşif testi (04, D-oturumu); TD-12 (tek değerli ürün) |
| B19 | Sonuç tipi: G5 "2 ondalık basamağa yuvarlanır" diyor; tam sayı fiyatlarla sonuç `int` (ör. `500`) dönerse gereksinim karşılanmış sayılır mı? | Sayısal değer önemlidir; `500` ile `500.0` eşit kabul edilir. Pytest karşılaştırmalarında `==` veya `pytest.approx` kullanılır. Dönüş tipinin `float` olmaması bir gereksinim ihlali değil, yalnızca gözlem olarak kaydedilir. | Keşif testi (04, K-oturumu) |
| B20 | Kayan nokta birikimi: Ara toplam ondalık TL değerlerinin çok sayıda satırda toplanmasıyla ikili kayan noktada hafifçe sapabilir (örn. 1000 × 0,10 TL = 99,99999999999). Eşik karşılaştırması matematiksel toplama mı, bilgisayardaki toplama mı göre yapılır? | G2 ve G3 ara toplamı matematiksel anlamda tanımlar: 0,10 TL × 1000 satır tam 100,00 TL'dir ve KARGOBEDAVA'nın 100 TL minimumunu sağlar. Bilgisayar gösterimindeki çok küçük sapma gereksinimi değiştirmez; beklenen sonuç matematiksel toplamla belirlenir. Bu nedenle bu durumda kupon etkisiz kalıyorsa gereksinime aykırıdır (düşük olasılıklı bir hata). Kara kutu BVA'sı tek ürünlü sepetle yapıldığı için bunu görmez. | Keşif testi (04, E-oturumu) |
| B21 | Çok büyük fiyat veya taşan toplam (`1e308 × 99`, `1e308 + 1e308`) | B4'e göre fiyat için üst sınır yoktur; ancak toplam sonlu bir tutar olmalıdır. Taşma nedeniyle `inf` veya `NaN` genel toplamı döndürmek geçersiz sonuçtur. Pratik bir müşteri senaryosu olmadığı için düşük öncelikli, keşif testinde gözlenir. | Keşif testi (04, B-oturumu) |
| B22 | Birim fiyatın "sayı" olması ne demektir? B3 sıfırdan büyük her sayıyı geçerli sayar, ancak `Decimal`, `complex`, `Fraction` gibi türler belirtilmemiş. | Sayı, Python `int` veya `float` demektir (`bool` hariç, bkz. B17). `Decimal`, `complex` ve diğer sayı türleri kapsam dışıdır; geçersiz kabul edilir (`ValueError`). Bu, B3'ü değiştirmez, yalnızca "sayı" kelimesinin kapsamını tanımlar. | Keşif testi (04, B-oturumu: `Decimal` ve `complex` fiyat) |

Not (test yöneticisi gözden geçirmesi): B1–B11 kara kutu sorumlusunun yazdığı hâliyle korunmuştur; TD'ler bu varsayımlara bağlıdır. B12–B22 test yöneticisi tarafından eklenmiştir. Bunların hiçbiri B1–B11'in varsayımlarını değiştirmez; yalnızca kara kutu modelinin dışında bırakılan girdiler (kupon boşluğu, `NaN`/`inf`, `2.0`/`True` adet, liste ürün, kayan nokta birikimi) için beklenen sonucu önceden belirler ve hangi oturumda denendiğini gösterir. Beklenen sonuç her zaman bu varsayımlardan türetilir, sistemin gerçek davranışından değil.

## 1.3 Test koşulları

Her test koşulu bir gereksinimden türetilmiştir; her gereksinimden en az bir test koşulu vardır.

| TK | Test koşulu | Gereksinim |
|---|---|---|
| TK-01 | Boş sepet reddedilir; en az bir ürün içeren sepet kabul edilir. | G1 |
| TK-02 | Sepet liste değilse veya bir ürün 2 elemanlı (birim fiyat, adet) çifti değilse reddedilir. | G1 |
| TK-03 | Birim fiyat 0'dan büyükse kabul, 0 veya negatifse reddedilir (sınır 0). | G1 |
| TK-04 | Birim fiyat sayı değilse reddedilir. | G1 |
| TK-05 | Adet 1–99 aralığındaysa kabul, 1'den küçük veya 99'dan büyükse reddedilir (sınırlar 1 ve 99). | G1 |
| TK-06 | Adet tam sayı değilse (ondalıklı sayı veya sayı olmayan değer) reddedilir. | G1 |
| TK-07 | Tek ürünlü sepette ara toplam birim fiyat × adettir. | G2 |
| TK-08 | Çok ürünlü sepette ara toplam, her satırın birim fiyat × adet değerlerinin toplamıdır. | G2 |
| TK-09 | INDIRIM10 kuponu ara toplam 200 TL veya üzerindeyse %10 indirim yapar, altındaysa yok sayılır (sınır 200). | G3 |
| TK-10 | 50TL kuponu ara toplam 300 TL veya üzerindeyse 50 TL indirim yapar, altındaysa yok sayılır (sınır 300). | G3 |
| TK-11 | KARGOBEDAVA kuponu ara toplam 100 TL veya üzerindeyse kargoyu ücretsiz yapar, altındaysa yok sayılır (sınır 100). | G3 |
| TK-12 | Listede olmayan kupon (boş metin ve metin olmayan değer dahil) `ValueError` fırlatır. | G3 |
| TK-13 | Kuponlar harf duyarlıdır: listedeki bir kuponun farklı harf büyüklüğüyle yazımı kabul edilmez. | G3 |
| TK-14 | Kupon verilmezse (`None`) indirim uygulanmaz. | G3 |
| TK-15 | Ara toplam 500 TL veya üzerindeyse kargo 0 TL, altındaysa 39,90 TL'dir (sınır 500). | G4 |
| TK-16 | Kargo, indirimden önceki ara toplama göre belirlenir: indirim kuponu tutarı 500 TL'nin altına düşürse de kargo 0 kalır; 500'ün altındaki sepette indirim kuponu kargoyu değiştirmez. | G4 |
| TK-17 | Genel toplam = ara toplam − indirim + kargo. | G5 |
| TK-18 | Genel toplam 2 ondalık basamağa yuvarlanır. | G5 |

## 1.4 İzlenebilirlik tablosu (G ↔ TK ↔ TD)

Test durumları Bileşen 2'de ([02_kara_kutu.md](02_kara_kutu.md)) tanımlıdır. Bir test durumu birden fazla test koşulunu kapsayabilir.

| Gereksinim | Test koşulu | Test durumları | Teknik |
|---|---|---|---|
| G1 | TK-01 | TD-08, TD-23, TD-24 | DP, BVA |
| | TK-02 | TD-09, TD-10, TD-11, TD-12 | DP |
| | TK-03 | TD-13, TD-25, TD-26, TD-27, TD-28 | DP, BVA |
| | TK-04 | TD-14 | DP |
| | TK-05 | TD-15, TD-16, TD-29 – TD-36 | DP, BVA |
| | TK-06 | TD-17, TD-18 | DP |
| G2 | TK-07 | TD-01, TD-05, TD-06, TD-23 | DP, BVA |
| | TK-08 | TD-02, TD-04, TD-24, TD-57, TD-60 | DP, BVA, KT1 |
| G3 | TK-09 | TD-02, TD-41 – TD-44, TD-59, TD-60, TD-73 | DP, BVA, KT1, KT2 |
| | TK-10 | TD-03, TD-45 – TD-48, TD-61, TD-62 | DP, BVA, KT1 |
| | TK-11 | TD-04, TD-37 – TD-40, TD-63, TD-64, TD-68, TD-74, TD-75 | DP, BVA, KT1, KT2 |
| | TK-12 | TD-19, TD-21, TD-22, TD-58 | DP, KT1 |
| | TK-13 | TD-20 | DP |
| | TK-14 | TD-01, TD-57 | DP, KT1 |
| G4 | TK-15 | TD-01, TD-05, TD-06, TD-49 – TD-52, TD-65, TD-68, TD-69, TD-70, TD-73 | DP, BVA, KT2 |
| | TK-16 | TD-53 – TD-56, TD-66, TD-67, TD-71, TD-72 | BVA, KT2 |
| G5 | TK-17 | TD-01, TD-02, TD-03 (ayrıca sonucu sayı olan her test durumu) | DP |
| | TK-18 | TD-07, TD-44, TD-56 | DP, BVA |

Kontrol: Her gereksinimin en az bir test koşulu, her test koşulunun en az bir test durumu vardır. TD-01 – TD-75 arasındaki her test durumu en az bir test koşuluna bağlıdır.
