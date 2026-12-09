# Beyaz kutu hazırlık notları (sunum, canlı görev, savunma)

> Issue: #15 · Sorumlu: beyaz kutu ve otomasyon (@elanur-kilic)
>
> Bu dosya rapor.pdf'e girmez; 4. haftadaki sunum ve savunma için hazırlık notudur. Kara kutu tarafının notları repodaki `docs/hazirlik_kara_kutu.md` dosyasındadır; canlı görevde hangi TD'lerin değişeceği orada senaryo senaryo yazılıdır.

---

## 1. Sunum notları: beyaz kutu bölümü (yaklaşık 2 dakika)

| Süre | Söylenecek | Gösterilecek |
|---|---|---|
| 0:00–0:25 | Kara kutu ekibinin 75 test durumunu pytest'e çevirdik. Her tablo bir test fonksiyonu, her satır `parametrize` ile ayrı test, kimliği TD numarası. Sonuçları `==` ile karşılaştırdık, çünkü `approx` yuvarlama hatasını gizlerdi. | `pytest -v` çıktısından birkaç satır |
| 0:25–0:50 | İlk çalıştırma: 75 testin 66'sı geçti, 9'u başarısız. Başarısız testleri silmedik, her biri bir hata kanıtı. | kanitlar/01 özet satırı |
| 0:50–1:20 | Kapsama: ilk ölçümde ifade ve dal kapsaması %100 çıktı, kapsanmayan dal yoktu. Yine de kodu okuyup dal kapsamasının ölçmediği 5 yer için ek test yazdık; biri (boşluklu kupon, TD-B04) yeni bir hata buldu. | kapsama/htmlcov ekran görüntüsü |
| 1:20–2:00 | Asıl ders: Yalnızca geçen 13 testle de %100 dal kapsamasına ulaşılıyor. Yani %100 kapsama hiçbir hatayı göstermeyebilir. Hataları sınır değer analizi ve karar tablosu buldu. İşe yaramayan yaklaşım: dal kapsamasının kendisi yeni hata bulmadı. | kanitlar/03 ve kanitlar/04 |

---

## 2. Canlı görevde beyaz kutu tarafı

Hoca bir gereksinimi değiştirdiğinde beklenen sonuçları kara kutu analizi verir (bkz. `docs/hazirlik_kara_kutu.md`). Beyaz kutu sorumlusu seçilirse ek olarak şunları anlatabilir:

1. Testte ne değişir? Değişen TD'lerin `pytest.param(...)` satırındaki beklenen değer güncellenir. Yeni sınır değerleri için ilgili `parametrize` listesine yeni satırlar eklenir; test fonksiyonu değişmez. Örnek: INDIRIM10 eşiği 250 olursa `test_bva_ara_toplam_esikleri` listesinde TD-43/TD-44'ün beklenen değeri 239.90/239.91 olur ve 249,98 – 250,01 için dört yeni satır eklenir.
2. Kodda ne değişir? İlgili satır: INDIRIM10 eşiği satır 29, 50TL satır 32, KARGOBEDAVA satır 35, kargo eşiği satır 4 (`UCRETSIZ_KARGO_SINIRI`), kargo ücreti satır 3, adet sınırı satır 17, fiyat kontrolü satır 15.
3. Kapsama değişir mi? Yalnızca eşik veya tutar değişiyorsa dal sayısı değişmez (28), kapsama %100 kalır. Yeni kural (ör. yeni kupon) yeni bir `elif` dalı ekler; onun doğru ve yanlış yolu için yeni testler gerekir, yoksa dal kapsaması düşer.

---

## 3. Olası savunma soruları (beyaz kutu)

1. İfade kapsaması ile dal kapsaması arasındaki fark nedir?
   İfade kapsaması çalıştırılan satır oranıdır. Dal kapsaması her karar noktasının (`if`, döngü) hem doğru hem yanlış yolunun çalıştırılma oranıdır. %100 dal kapsaması %100 ifade kapsamasını gerektirir, tersi doğru değildir. Örnek: satır 29'daki `if ara_toplam > 200` yalnızca 270 ile denenirse satır 30 çalışır (ifade tam), ama "yanlış" yolu denenmemiş olur (dal eksik).

2. `coverage report -m` çıktısındaki `Missing` ve `BrPart` ne anlama gelir?
   `Missing` hiç çalışmayan satırları, `BrPart` (partial branch) yalnızca bir yolu çalışmış karar noktalarını gösterir. Bizde ikisi de boş/0.

3. Neden `--branch` ve `--include=sistemler/sepet.py` kullandınız?
   `--branch` olmadan coverage yalnızca ifade kapsamasını ölçer. `--include` ölçümü test edilen dosyayla sınırlar; yoksa test dosyaları ve diğer sistemler de sonuca karışır.

4. Kapsama baştan %100'dü. O zaman 3.3'te neden ek test yazdınız?
   Dal kapsaması `or` ile bağlı koşullardaki alt koşulların her birini ayrı ölçmez, dalsız satırların doğruluğuna da bakmaz. Kodu okuyunca satır 15 ve 17'deki `isinstance(..., bool)` alt koşullarının hiç doğru olmadığını, satır 24'ün kuponu değiştirdiğini ve döngüde geçersiz ürünün hep ilk sırada denendiğini gördük. TD-B04 bu sayede yeni bir hata buldu.

5. %100 dal kapsaması tüm hataları bulduğunuz anlamına gelir mi?
   Hayır. Yalnızca geçen 13 testle de %100 dal kapsamasına ulaştık, hiçbiri hata göstermedi. Fiyat 0, adet 0 ve INDIRIM10 eşiği hatalarının satırları tam kapsanmıştı; hata yalnızca sınır değerde görünüyor. Metin olmayan kupon hatası ise eksik bir kontrol; kodda olmayan bir satır kapsama ile ölçülemez.

6. Sayıları neden `pytest.approx` ile değil `==` ile karşılaştırdınız? Ondalıklı sayılarda bu tehlikeli değil mi?
   Genelde tehlikelidir, ama G5 sonucun 2 ondalığa yuvarlanmasını istiyor. Doğru yuvarlanmış sonuç, `139.90` sabitiyle aynı ondalıklı sayıya denk gelir. `approx` kullansaydık yuvarlama hiç yapılmasa da test geçerdi; yani G5'i test etmemiş olurduk.

7. TD-22 neden "DID NOT RAISE" değil de `AttributeError` ile başarısız oldu?
   Sistem `10` kuponunda `kupon.strip()` çağırıp `AttributeError` fırlattı. `pytest.raises(ValueError)` yalnızca `ValueError` bekler, başka tür hatayı yakalamaz ve test başarısız olur. Gereksinim "tüm geçersiz girdiler için ValueError" dediği için bu doğru davranış: başka tür hata da gereksinime aykırıdır.

8. Başarısız testleri neden `xfail` ile işaretlemediniz?
   `xfail` testi "beklenen başarısızlık" sayıp raporu yeşil gösterir ve kanıtı gizler. Başarısız test, gereksinime göre beklenen sonuçla gerçekleşen sonucun farklı olduğunun kanıtıdır ve hata raporunda TD numarasıyla anılır.

9. Bir test başarısız olduğunda hatanın kodda mı testte mi olduğuna nasıl karar verdiniz?
   Önce gereksinimi yeniden okuduk ve beklenen sonucu elle yeniden hesapladık. Örnek TD-43: G3 "en az 200 TL ise %10 indirim" diyor, 200 dahil, beklenen 219,90 doğru; kod 239,90 döndürüyor. Satır 29'da `> 200` yazıyor, yani hata kodda.

10. `parametrize` neden kullandınız?
    Aynı test mantığını farklı değerlerle tekrar yazmamak için. Her satır ayrı bir test olarak çalışır ve ayrı raporlanır; bir sınır değeri başarısız olunca diğerleri yine çalışır. Satır kimliğini TD numarası yaptığımız için çıktı rapor tablosuyla eşleşir.

11. `conftest.py` ne işe yarıyor?
    pytest onu otomatik yükler. Bizimkisi `sistemler/` klasörünü Python'un içe aktarma yoluna ekliyor; bu sayede testlerde `from sepet import sepet_toplami` yazabiliyoruz. Hocanın dosyası olduğu için değiştirilmedi.

12. Hangi hatayı beyaz kutu buldu, hangisini kara kutu?
    Kara kutu testleri 6 hatayı buldu (TD-20, 22, 26, 30, 43 ve 55/56/66/67 grubu). Beyaz kutu kod okumasıyla eklenen TD-B04 boşluk kırpma hatasını buldu. Dal kapsaması ölçümünün kendisi yeni hata bulmadı, ama testlerin kodun tamamını çalıştırdığını doğruladı.
