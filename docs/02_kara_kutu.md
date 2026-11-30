# 2. Kara kutu test tasarımı

> Issue: #4–#7 · Sorumlu: kara kutu

Her test durumu: **kimlik, test koşulu, ön koşul, girdi, beklenen sonuç**.

## 2.1 Denklik payları
Girdiler: sepet (liste), ürün (tuple), birim fiyat, adet, kupon, ara toplam.

| Girdi | Geçerli paylar | Geçersiz paylar |
|---|---|---|
| | | |

Test durumları + **denklik payı kapsama oranı** = kapsanan pay / toplam pay.

## 2.2 Sınır değer analizi
Sıralı girdiler: birim fiyat, adet, ara toplam eşikleri (100 / 200 / 300 / 500).

| Girdi / Sınır | 2 değerli BVA | 3 değerli BVA |
|---|---|---|
| | | |

2 değerli ile 3 değerli BVA farkını bir örnekle açıkla.

## 2.3 Karar tablosu 1 — Kupon ve indirim kuralları
Koşullar, eylemler → tam tablo → sadeleştirilmiş tablo → hangi sütunlar neden birleşti.

## 2.4 Karar tablosu 2 — Kargo kuralları
Koşullar, eylemler → tam tablo → sadeleştirilmiş tablo → hangi sütunlar neden birleşti.
