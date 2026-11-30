# 7. Hata raporları ve değerlendirme

> Issue: #12, #13 · Sorumlu: test yöneticisi (+ hepsi)

## 7.1 Hata raporları

### H-01
| Alan | İçerik |
|---|---|
| Kimlik | H-01 |
| Başlık | |
| Tarih ve raporlayan | |
| Test nesnesi ve ortam | sistemler/sepet.py, Python 3.10, … |
| İlgili gereksinim ve test durumu | |
| Tekrar üretme adımları | |
| Beklenen sonuç | |
| Gerçekleşen sonuç | |
| Önem derecesi (severity) | |
| Öncelik (priority) | |
| Hatayı bulan teknik | |
| Kanıt | `kanitlar/…` |

## 7.2 Değerlendirme (1–2 sayfa)
- Hangi hatayı hangi teknik buldu?
- Hangi teknik hiçbir şey bulmadı?
- Bir dahaki sefere neyi farklı yapardık?

### 7.2.1 Kara kutu tekniklerinin katkısı

> Sorumlu: kara kutu (@TedT002). #8'deki testler çalıştırıldıktan sonra doldurulur. Her TD'nin hangi teknikten geldiği 02_kara_kutu.md'deki numara aralığından bellidir.

| Teknik | Test durumları | TD sayısı | Başarısız TD'ler | Bulunan hatalar (H-xx) | Yorum |
|---|---|---|---|---|---|
| Denklik payları | TD-01 – TD-22 | 22 | | | |
| Sınır değer analizi, 2 değerli | 2.2.2'de "2 değerli = E" olan satırlar | 18 değer | | | |
| Sınır değer analizi, 3 değerli (2 değerliye ek) | 2.2.2'de "2 değerli = H" olan satırlar | 17 değer | | | |
| Karar tablosu 1 (kupon ve indirim) | TD-57 – TD-64 | 8 | | | |
| Karar tablosu 2 (kargo) | TD-65 – TD-75 | 11 | | | |

Doldururken cevaplanacak sorular:
- Hangi hata yalnızca 3 değerli BVA'nın eklediği değerlerle bulundu (2 değerli BVA kaçırdı mı)?
- KT2'de sadeleştirilmiş tablonun dışında kalan (birleştirilen) sütun testleri ek bir hata buldu mu? Bulduysa sadeleştirmenin riski için örnek olur.
- Hiç hata bulmayan teknik hangisi, neden? (ör. hata o tekniğin modellediği bölgede değildi)
- Aynı hatayı birden fazla teknik bulduysa hangisi daha "ucuz" buldu (daha az test durumuyla)?
- Kara kutu testlerinin hiçbirinin bulamadığı, yalnızca dal kapsaması veya keşif testiyle bulunan hata var mı? Varsa kara kutu modelinde neyin eksik olduğunu gösterir.

## 7.3 Yapay zekâ kullanım beyanı
Hangi araçla ne yaptığımızı anlatan paragraf.
