# Savunma hazırlığı: test yöneticisi

Rol: @lilahoshi. Kendi bölümü: risk analizi (06), keşif testi (04), kullanıcı hikâyesi (05), hata raporları ve değerlendirme (07), test esasındaki belirsizlikler (01). Kara kutu için `docs/hazirlik_kara_kutu.md` var; buraya yalnızca referans verilir.

## Kendi bölümü

1. Risk analizinde kaç risk belirlediniz, puanları nasıl verdiniz?
Cevap: 6 risk; her biri için olasılık ve etki 1–5 ve gerekçeli: R1 eşik hatası 5×4=20, R2 kargo yanlış tutara göre 4×4=16, R3 geçersiz girdi kabulü 4×3=12, R4 harf duyarlılığı 3×3=9, R5 geçersiz kuponda ValueError dışı hata 4×2=8, R6 yuvarlama ve kayan nokta 3×2=6. Toplam 71. Analiz test öncesi yalnızca gereksinimlerden yapıldı.

2. Riskler tasarımı nasıl etkiledi?
Cevap: R1 ve R2 toplamın %51'i (36/71); 75 TD'nin 34'ü bunlara ayrıldı (22 + 12). R1 için 3 değerli BVA ve karar tablosu 1, R2 için karar tablosu 2 ve kargo eşiğinde indirimli BVA. R3 denklik payları ve sınırlar; R4–R6 az TD aldı, kalanı keşif ve ek testlere bırakıldı.

3. Risk analizi gerçekleşenle uyuştu mu?
Cevap: Evet: altı riskin her birinde en az bir hata bulundu (R1: H-02, R2: H-01, R3: H-03/H-04/H-07, R4: H-05, R5: H-06, R6: H-09). En yüksek riskler (R1, R2) en yüksek önemli hatalar (H-01, H-02) oldu.

4. Önem derecesi ile öncelik arasındaki fark nedir? Örnek verin.
Cevap: Önem etkinin büyüklüğü, öncelik düzeltme sırasıdır. H-06 (AttributeError) önem düşük, öncelik orta: müşteriye zarar vermez ama G0'ı doğrudan ihlal eder ve düzeltmesi kolaydır. H-01 hem önem hem öncelik yüksek: müşteriden 39,90 TL fazla alınır.

5. H-01'i anlatın ve gösterin.
Cevap: Kargo indirimden önceki ara toplama göre belirlenmeli (G4). `[(500.0, 1)]` ve `INDIRIM10`: beklenen 450.00, gerçekleşen 489.9 (indirim sonrası 450 < 500 olduğu için 39,90 eklenmiş). Komut: `python3 -c "import sys; sys.path.insert(0,'sistemler'); from sepet import sepet_toplami; print(sepet_toplami([(500.0, 1)], 'INDIRIM10'))"`. Testler: TD-55, TD-56, TD-66, TD-67.

6. Keşif testi nedir, şartnameniz neydi?
Cevap: Deneyime dayalı, zaman sınırlı (30–45 dk) bir oturum. Şartname: kara kutu modelinin dışındaki girdilerle (kupon yazımı ve türü, NaN/inf, 2.0 ve True adet, bozuk yapı, çok satırlı ondalık sepet) ve kupon ile 500 TL eşiğinin etkileşimiyle keşfetmek; gereksinime aykırı kabul, yanlış hata türü ve eşik çevresindeki hesaplama hatalarını bulmak için. 130 deneme yapıldı, hata tahmini tablosunda 46 girdi var.

7. Keşif testinde bulduğunuz ama kara kutunun bulamadığı şey nedir?
Cevap: H-09 (1000 × 0,10 TL ve KARGOBEDAVA → 139.9, beklenen 100.0: ara toplam kayan noktada 99.9999999999986), noktasız ı (`ındirim10`) ve `inf`/taşma. Nedeni: kara kutu testleri tek ürünlü sepetle ve tek küçük harf temsilcisiyle yazıldı.

8. H-09 ile B5 arasındaki ilişki nedir? Çelişmiyor mu?
Cevap: B5 "eşik karşılaştırmaları yuvarlanmamış ara toplamla yapılır" der; bu matematiksel ara toplamdır. 99.9999999999986 gerçek ara toplam değil, ikili kayan nokta toplama hatasıdır. Bulgu B5 ile çelişmez; B5'in kayan noktada fiilen uygulanamayabileceğini gösterir. Önem düşük, çünkü yalnızca 1000+ satırlı ondalık sepette görülür.

9. Belirsizlik olarak neleri ekledin ve en önemlisi hangisi?
Cevap: B1–B11 kara kutu sorumlusundan; ben B12–B22'yi ekledim: kupon boşluğu, NaN/inf, tek kupon, indirimin ara toplamdan büyük olamaması, genel toplamın hep pozitif olması, 2.0 ve True adet, liste ürün ve tuple sepet, dönüş tipi, kayan nokta birikimi, taşma. B12 (boşluk) en tartışmalısı: gereksinim sessiz, bu yüzden H-08 düşük önemde.

10. İndirim ara toplamdan büyük olabilir mi, toplam negatif olabilir mi?
Cevap: Hayır. INDIRIM10 ara toplamın %10'u, 50TL yalnızca ara toplam ≥ 300 iken uygulandığı için indirim ara toplamı aşamaz (en az 250 kalır). Kargo ≥ 0 olduğundan genel toplam hep pozitif; en küçük sonuç 0,01 TL fiyatla 39,91 TL (B15, B16). Bu bir test oracle'ı olarak kullanılır.

11. Kullanıcı hikâyeniz ve kabul kriterleriniz nedir?
Cevap: "Bir online alışveriş müşterisi olarak, sepetime geçerli bir kupon kodu girmek istiyorum, böylece koşulu sağladığımda indirimden veya ücretsiz kargodan yararlanayım." INVEST gerekçeli. 6 Given/When/Then kriteri: örn. KK1 250 TL ve INDIRIM10 → 264,90 (TD-02); KK2 tam 200 TL → 219,90 (TD-43); KK3 olumsuz: INDIRIM20 → ValueError (TD-19); KK4 harf duyarlılığı (TD-20); KK5 minimum sağlanmıyor → 189,90 (TD-59); KK6 500 TL ve kargo (TD-66).

12. Hangi teknik hangi hatayı buldu, hiçbir şey bulmayan teknik hangisi?
Cevap: 2 değerli BVA 18 değerle H-01 – H-04'ü; denklik payı H-05 ve H-06'yı; karar tablosu 2 H-01'i (TD-66, TD-67); beyaz kutu ek test H-08'i (TD-B04); yalnızca keşif H-07 (NaN/inf) ve H-09'u (kayan nokta birikimi) buldu. Karar tablosu 1 hiçbir şey bulmadı: hatalar onun modellemediği bölgedeydi (eşik anları, kargo, kupon yazımı). Dal kapsaması da hiç yeni hata bulmadı.

13. 3 değerli BVA işe yaradı mı?
Cevap: Bu sistemde yeni hata bulmadı; ek 17 değerden yalnızca TD-56 başarısız oldu ve H-01'in tekrarıydı. Dürüst değerlendirme: 2 değerli yetiyordu, 3 değerli sigorta oldu (örnek 2.2.3'teki tek noktalı hata türü için).

14. Yapay zekâ kullanımınız nedir?
Cevap: 07'nin 7.3 bölümünde yazılı: Claude Code (Anthropic) pytest kodunun TD tablolarından üretiminde, ek beyaz kutu testlerinde, keşif betiklerinde, doküman taslaklarında, derleme ve paket betiklerinde ve tutarlılık kontrolünde kullanıldı. Tasarım kararlarını (paylar, sınırlar, karar tabloları, varsayımlar, risk puanları) biz savunmada açıklayacağız.

15. Bir dahaki sefere neyi farklı yapardınız?
Cevap: Kupon yazım varyantlarını (boşluk, harf, farklı karakter) ve NaN/bool paylarını kara kutu modeline baştan alırdık; çok satırlı ondalık sepetle de eşik testi yapardık; 3 değerli BVA'yı seçici kullanırdık; belirsizlikler (B12, B11) için ürün sahibinden karar isterdik.

## Çapraz sorular

16. (Kara kutu) Kaç denklik payı var ve kapsama oranı nedir?
Cevap: 7 girdi, 29 pay (15 geçerli, 14 geçersiz), kapsama 29/29. 7 geçerli TD geçerli payları, 15 geçersiz TD geçersiz payları kapsar. Detay: `docs/hazirlik_kara_kutu.md`.

17. (Kara kutu) Karar tablosu 2'de neden 3 sütun olanaksız?
Cevap: S2, S4, S6: ara toplam 500 veya üzeriyse 100'den de büyüktür, yani C1 = E iken C3 = H olamaz. 12 − 3 = 9 uygulanabilir sütun; birleşince 4 kural.

18. (Beyaz kutu) Kapsama %100 iken neden hata var?
Cevap: Kapsama çalıştırmayı ölçer, doğruluğu değil. İfade 36/36, dal 28/28 (%100); buna rağmen 80 sepet testinin 10'u başarısız (hatta yalnızca geçen 13 testlik alt kümeyle bile %100 dal kapsamasına ulaşılıyor). Örnek: `>` ile `>=` farkı yalnızca tam 200,00'de görünür (H-02).

19. (Beyaz kutu) Ek 5 test (TD-B01 – TD-B05) neden yazıldı?
Cevap: İlk ölçümde zaten %100 dal kapsaması vardı; dal kapsamasının ayırt etmediği bileşik koşul alt ifadelerini (`int` fiyat, `bool` fiyat/adet), çok ürünlü döngüdeki ikinci geçersiz ürünü ve dalsız satır 24'teki `kupon.strip()` davranışını denemek için yazıldı. TD-B04 yeni bir hata (H-08) buldu.

20. (Genel) 80 sepet testinin 10'u başarısız; neden bu başarılı bir sonuç?
Cevap: Amaç kodu düzeltmek değil, bilerek bırakılmış hataları bulup raporlamak. 10 başarısız test 7 hata raporuna (H-01 – H-06 ve H-08) karşılık gelir; H-07 (NaN/inf) ve H-09 (kayan nokta birikimi) ise keşif oturumunda bulundu. Toplam 9 hatanın her birinin tekrar üretme komutu ve kanıt dosyası var.
