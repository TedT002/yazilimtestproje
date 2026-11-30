# 1. Test esası ve test koşulları

> Issue: #1, #2 · Sorumlu: test yöneticisi (@lilahoshi) + kara kutu (@TedT002)

## 1.1 Gereksinimler
G1–G5 (bkz. README). Her gereksinimi alt maddelere ayır (ör. G1a sepet boş olamaz, G1b fiyat > 0, G1c adet 1–99 tam sayı).

## 1.2 Belirsizlikler ve varsayımlar

Aşağıdaki varsayımlar kara kutu test tasarımında (Bileşen 2) beklenen sonuçları belirlemek için kullanılmıştır. Test yöneticisi (#1) bu listeyi gözden geçirip genişletecektir.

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
