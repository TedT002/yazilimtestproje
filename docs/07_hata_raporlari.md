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

> Issue: #18 · Sorumlu: kara kutu (@TedT002)
>
> Kaynak: `kanitlar/01_pytest_ilk_calistirma_kara_kutu.txt` (TD-01 – TD-75: 66 geçti, 9 başarısız). Her TD'nin hangi teknikten geldiği 02_kara_kutu.md'deki numara aralığından bellidir. Hata numaraları (H-xx) 7.1'deki raporlar yazıldığında bu tabloya eklenecek; şimdilik hatalar kısa adlarıyla anılıyor.

| Teknik | Test durumları | TD sayısı | Başarısız TD'ler | Bulunan hatalar | Yorum |
|---|---|---|---|---|---|
| Denklik payları | TD-01 – TD-22 | 22 | TD-20, TD-22 | Kupon harf duyarsız; metin olmayan kupon `ValueError` yerine `AttributeError` fırlatıyor | Bulduğu iki hata da yalnızca bu teknikte var: geçersiz kupon payları (DP-K6, DP-K8) başka hiçbir teknikte denenmedi. Fiyat 0 ve adet 0 hatalarını kaçırdı, çünkü geçersiz pay temsilcileri sınırdan uzak seçildi (−5, −3). |
| Sınır değer analizi, 2 değerli | 2.2.2'de "2 değerli = E" olan satırlar (TD-08, 23, 26, 27, 30, 31, 34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 55) | 18 değer | TD-26, TD-30, TD-43, TD-55 | Fiyat 0 kabul ediliyor; adet 0 kabul ediliyor; INDIRIM10 tam 200 TL'de uygulanmıyor; kargo indirim sonrası tutara göre hesaplanıyor | En verimli teknik: 18 değerle 4 ayrı hata. Hataların üçü (fiyat 0, adet 0, 200 eşiği) yalnızca tam sınır değerinde görünüyor ve başka hiçbir kara kutu tekniği bunları bulmadı. |
| Sınır değer analizi, 3 değerli (2 değerliye ek) | 2.2.2'de "2 değerli = H" olan satırlar (TD-24, 25, 28, 29, 32, 33, 36, 37, 40, 41, 44, 45, 48, 49, 52, 53, 56) | 17 değer | TD-56 | Yeni hata yok (TD-56, TD-55'in bulduğu kargo hatasının ikinci kanıtı) | 17 ek değer yeni bir hata bulmadı. Bu koddaki hatalar sınırın iç tarafında (≥ yerine >, 0 dahil) olduğu için 2 değerli küme yetti. |
| Karar tablosu 1 (kupon ve indirim) | TD-57 – TD-64 | 8 | — | Yok | Hiç hata bulmadı. Her kural için eşikten uzak birer temsilci değer seçildi (ör. KT1-K4 ara 270 ile denendi); INDIRIM10'un 200 eşiğindeki hata yalnızca tam 200'de görünüyor. Kupon metnine (harf, boşluk, tip) dair hatalar ise tablonun koşullarında yok. |
| Karar tablosu 2 (kargo) | TD-65 – TD-75 | 11 | TD-66, TD-67 | Kargo indirim sonrası tutara göre hesaplanıyor (2 değerli BVA'nın TD-55'te bulduğu hata) | Hatayı yalnızca birleştirilen S3 sütununun ayrı testleri buldu. Sadeleştirilmiş tablo için kural başına tek test yazılsaydı KT2-K1, kuponsuz S1 (TD-65) ile denenecek ve hata kaçacaktı. |

Sorulara cevaplar:

- Yalnızca 3 değerli BVA'nın eklediği değerlerle bulunan hata var mı? Yok. 3 değerli BVA'nın tek başarısız testi TD-56, 2 değerli TD-55'in zaten gösterdiği kargo hatasını tekrar gösterdi. 3 değerli BVA bu sistemde 17 ek test maliyetine karşılık yeni bir hata getirmedi. Yine de gereksiz değildi: sınır koşulu tek noktayı kontrol eden bir karşılaştırmayla yazılmış olsaydı (ör. `adet == 100 ise hata ver`, bkz. 2.2.3) hatayı yalnızca 3 değerli kümenin eklediği değerler (101) yakalardı. Bu kodda böyle bir hata yoktu.
- KT2'de birleştirilen sütun testleri ek hata buldu mu? Evet, sadeleştirmenin riskine somut örnek. S1, S3, S5 "kupon sonucu değiştirmez" varsayımıyla tek kurala (KT2-K1) birleştirildi. Kod bu varsayımı tam S3'te bozuyor: indirim kuponu tutarı 500'ün altına düşürünce kargo ekleniyor (TD-66, TD-67). Kural başına tek test yazılsaydı hata kaçardı.
- Hiç hata bulmayan teknik hangisi, neden? Karar tablosu 1. Koddaki kupon mantığının kural düzeyindeki davranışı (hangi kupon hangi indirimi verir, eşik altında kupon yok sayılır) doğru. Hatalar ya eşiğin tam üstünde (BVA'nın alanı) ya da kupon metninin biçiminde (denklik paylarının alanı) duruyor. Yani hata bu tekniğin modellediği bölgede değildi.
- Aynı hatayı birden fazla teknik bulduysa hangisi daha ucuz buldu? Birden fazla teknikle bulunan tek hata kargo hatası. 2 değerli BVA onu 18 değerden birinde (TD-55), KT2 ise 11 testten ikisinde (TD-66, TD-67) buldu. Ama KT2'nin sadeleştirilmiş hali (4 test) hatayı bulamazdı; bulabilmek için birleştirilen sütunları ayrıca test etmek gerekti. BVA bu hata için daha ucuz.
- Kara kutu testlerinin bulamadığı, yalnızca dal kapsaması veya keşif testiyle bulunan hata var mı? Bir tane: kuponun baş ve son boşluklarının silinmesi. Bunu beyaz kutu kod okuması buldu (TD-B04, bkz. 7.2.2). Kara kutu modelinde kupon için "boşluk içeren metin" diye bir pay yoktu; bu, denklik paylarını türetirken metin girdilerinin biçimine (boşluk, harf büyüklüğü, tip) yeterince bakmadığımızı gösteriyor. Dal kapsaması ölçümünün kendisi yeni hata bulmadı. Keşif testi sonuçları (#10) geldiğinde bu madde güncellenecek.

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

## 7.3 Yapay zekâ kullanım beyanı
Hangi araçla ne yaptığımızı anlatan paragraf.
