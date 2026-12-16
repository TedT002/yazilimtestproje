# 5. Kullanıcı hikâyesi ve kabul kriterleri

> Issue: #11 · Sorumlu: test yöneticisi

## 5.1 Hikâye

Özellik: Sepete kupon uygulama (`sepet_toplami` fonksiyonunun `kupon` parametresi; G3, G4, G5).

"Bir online alışveriş müşterisi olarak, sepetime geçerli bir kupon kodu girmek istiyorum, böylece kuponun koşulunu sağladığımda indirimden veya ücretsiz kargodan yararlanıp ödeyeceğim tutarı düşürebileyim; kuponu yanlış yazarsam da bunu açık bir hata ile öğreneyim."

Kupon kuralları (gereksinimlerden): `INDIRIM10` ara toplam en az 200 TL ise %10 indirim, `50TL` ara toplam en az 300 TL ise 50 TL indirim, `KARGOBEDAVA` ara toplam en az 100 TL ise kargo ücretsiz. Kargo ücreti, ara toplam 500 TL veya üzerindeyse 0 TL, değilse 39,90 TL'dir ve indirimden önceki ara toplama göre belirlenir. Listede olmayan kupon `ValueError` fırlatır; minimum tutarı sağlanmayan kupon yok sayılır.

## 5.2 INVEST kontrolü

| Ölçüt | Sağlanıyor mu? | Açıklama |
|---|---|---|
| Independent (Bağımsız) | Evet | Hikâye yalnızca sepet toplamı hesabına (G2) dayanır; ödeme, kullanıcı hesabı veya stok gibi başka bir hikâyeyi beklemez. Fonksiyon durum tutmadığı için kabul kriterleri birbirinden bağımsız ve herhangi bir sırayla denenebilir. Tek bağımlılık kargo kuralıdır (G4), ancak o da aynı fonksiyon içinde olduğundan ayrı bir teslimat gerektirmez. |
| Negotiable (Pazarlığa açık) | Evet | Hikâye çözümü dayatmaz: yeni kupon eklemek, eşikleri değiştirmek (ör. INDIRIM10'u 250 TL yapmak) veya kupon girişinde boşlukları kırpmak gibi ayrıntılar ürün sahibiyle konuşulabilir. Hikâye kuponun ne olduğunu değil, müşterinin ne kazanacağını söyler. |
| Valuable (Değerli) | Evet | Müşteri ödeyeceği tutarı doğrudan düşürür (ör. 250 TL'lik sepette 25 TL indirim); işletme için kampanya aracıdır. Yanlış kuponun hata vermesi, müşterinin sessizce indirimsiz ödeme yapmasını önler. |
| Estimable (Tahmin edilebilir) | Evet | Kapsam sınırlıdır: üç kupon, her birinin tek bir eşiği ve tek bir hesap kuralı vardır. Girdi ve çıktı net (`urunler`, `kupon` → genel toplam veya `ValueError`) olduğundan çaba tahmini yapılabilir. |
| Small (Küçük) | Evet | Tek bir fonksiyon ve üç kupon kuralı; bir iterasyonda tasarlanıp test edilebilir. Hikâye bölünmek istenirse kupon başına bir hikâye (INDIRIM10, 50TL, KARGOBEDAVA) çıkar; ancak ortak kural (geçersiz kupon, kargo etkileşimi) tek hikâyede kalmak istenir. |
| Testable (Test edilebilir) | Evet | Her kural sayısal olarak sınanabilir: eşikler (100, 200, 300, 500), indirim oranları ve kargo ücreti (39,90) belirli sayılardır. Beklenen sonuç gereksinimden elle hesaplanabilir; geçersiz kupon için gözlenebilir bir sonuç (`ValueError`) vardır. 5.3'teki her kriter somut bir girdi ve çıktı içerir. |

## 5.3 Kabul kriterleri

Tüm kriterlerde hesap gereksinimlerden (G2–G5) elle yapılmıştır. Çıktı birimi TL'dir ve 2 ondalık basamağa yuvarlanmıştır.

KK1 (olumlu, indirim kuponu) — Given sepette 2 adet 80,00 TL'lik ve 2 adet 45,00 TL'lik ürün var (ara toplam 250,00 TL) When müşteri `INDIRIM10` kuponunu girer Then %10 indirim (25,00 TL) uygulanır, ara toplam 500 TL'nin altında olduğu için 39,90 TL kargo eklenir ve genel toplam 264,90 TL olur (250,00 − 25,00 + 39,90).
Doğrulayan test durumu: TD-02 (kuponun doğru uygulanması); TD-60 aynı kuralı ikinci bir sepetle sınar (270 − 27 + 39,90 = 282,90).

KK2 (eşik, tam 200 TL) — Given sepette tek ürün var: birim fiyat 200,00 TL, adet 1 (ara toplam tam 200,00 TL) When müşteri `INDIRIM10` kuponunu girer Then kuponun minimum tutarı (en az 200 TL) sağlandığı için indirim uygulanır: 200,00 − 20,00 + 39,90 = 219,90 TL. Eşiğin hemen altında (199,99 TL) kupon yok sayılır ve sonuç 239,89 TL, hemen üstünde (200,01 TL) sonuç 219,91 TL'dir.
Doğrulayan test durumları: TD-43 (tam eşik, 219.90), TD-42 (199,99 → 239.89), TD-44 (200,01 → 219.91), TD-41 (199,98 → 239.88).

KK3 (olumsuz, geçersiz kupon) — Given sepette tek ürün var: birim fiyat 150,00 TL, adet 1 When müşteri listede olmayan `INDIRIM20` kuponunu girer Then sistem `ValueError` fırlatır ve hiçbir tutar hesaplanmaz. Aynı sonuç ara toplamı yüksek bir sepette (350,00 TL, kupon `YILBASI`) de geçerlidir; hata ara toplamdan bağımsızdır.
Doğrulayan test durumları: TD-19 (`INDIRIM20`), TD-58 (`YILBASI`, ara toplam 350), TD-21 (boş metin `""`), TD-22 (metin olmayan `10`).

KK4 (olumsuz, harf duyarlılığı) — Given sepette tek ürün var: birim fiyat 150,00 TL, adet 1 When müşteri kuponu `indirim10` (küçük harfle) girer Then kupon geçerli sayılmaz ve sistem `ValueError` fırlatır; yalnızca büyük harfle yazılmış `INDIRIM10` geçerlidir.
Doğrulayan test durumu: TD-20.

KK5 (minimum tutar sağlanmıyor, hata yok) — Given sepette tek ürün var: birim fiyat 150,00 TL, adet 1 (ara toplam 150,00 TL, INDIRIM10 minimumu olan 200 TL'nin altında) When müşteri `INDIRIM10` kuponunu girer Then hata fırlatılmaz, kupon yok sayılır ve genel toplam 189,90 TL olur (150,00 + 39,90). Aynı kural `50TL` için ara toplam 250 TL iken (sonuç 289,90 TL) ve `KARGOBEDAVA` için ara toplam 80 TL iken (sonuç 119,90 TL) geçerlidir.
Doğrulayan test durumları: TD-59 (INDIRIM10), TD-61 (50TL), TD-63 (KARGOBEDAVA).

KK6 (kupon ve kargo eşiği birlikte) — Given sepette 2 adet 250,00 TL'lik ürün var (ara toplam tam 500,00 TL, kargo eşiğinde) When müşteri `INDIRIM10` kuponunu girer Then kargo indirimden önceki ara toplama (500,00 ≥ 500) göre belirlenir ve 0 TL olur; indirim sonrası tutar 450,00 TL'ye düşse bile kargo eklenmez. Genel toplam 450,00 TL'dir (500,00 − 50,00 + 0). Karşılaştırma: ara toplam 480,00 TL olan sepette (4 adet 120,00 TL) aynı kuponla kargo 39,90 TL eklenir ve sonuç 471,90 TL olur (480 − 48 + 39,90).
Doğrulayan test durumları: TD-66 (500,00 → 450.00), TD-55 (tek ürün 500,00 → 450.00), TD-71 (480,00 → 471.90).

## 5.4 Kapsam notu

KK1–KK6 `INDIRIM10` ağırlıklıdır. Diğer iki kuponun olumlu senaryoları aynı biçimde sınanır: `50TL`, 360 TL'lik sepette 349,90 TL (TD-03: 360 − 50 + 39,90) ve tam 300,00 TL'de 289,90 TL (TD-47) verir; `KARGOBEDAVA`, 150 TL'lik sepette 150,00 TL (TD-64) ve tam 100,00 TL'de 100,00 TL (TD-39) verir. Bu test durumları kabul kriterlerinin kapsamını genişletir ve 02'deki karar tablosu 1'in kurallarıyla örtüşür.

Kriter ve test durumu ilişkisi, 1.4 izlenebilirlik tablosundaki G3 (TK-09 – TK-14) ve G4 (TK-15, TK-16) satırlarıyla uyumludur.
