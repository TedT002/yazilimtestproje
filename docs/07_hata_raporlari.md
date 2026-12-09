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

## 7.3 Yapay zekâ kullanım beyanı
Hangi araçla ne yaptığımızı anlatan paragraf.
