# Teslim bildirimi (öğretim elemanına)

Issue: #17

---

Konu: Yazılım Testi Dönem Ödevi, Grup F, Sistem 6 (Sepet ve kupon) teslimi

Sayın hocam,

Grup F olarak Sistem 6 (Sepet ve kupon, `sepet.py`) için hazırladığımız dönem ödevi teslimini ekte iletiyoruz.

Grup üyeleri ve rol dağılımı:
- TedT (GitHub: @TedT002) — Kara kutu sorumlusu: test esası ve test koşulları, denklik payları, sınır değer analizi (2 ve 3 değerli), iki karar tablosu
- Elanur Kılıç (GitHub: @elanur-kilic) — Beyaz kutu ve otomasyon sorumlusu: pytest testleri, ifade ve dal kapsaması, ek testler
- Leyla (GitHub: @lilahoshi) — Test yöneticisi: risk analizi, keşif testi, kullanıcı hikâyesi, hata raporları, raporun derlenmesi

Teslim paketi: `GrupF_Sistem6.zip`. İçerik: `rapor.pdf` (7 bileşenin tamamı), `tests/` (pytest testleri), `kapsama/` (coverage HTML raporu), `kanitlar/` (yürütme ve hata kanıtları). Paket, `conftest.py` ve `sistemler/` dosyalarının değiştirilmemiş kopyalarını da içerir; paketi açıp `pytest` çalıştırdığınızda 80 sepet testi (örneklerle toplam 86 test) çalışır, 10'u sistemdeki hatalar nedeniyle başarısız olur.

Kısa özet: 80 test (75 kara kutu, 5 beyaz kutu ek), ifade ve dal kapsaması %100, 9 hata raporu (H-01 – H-09). Sistem kodunda herhangi bir değişiklik yapılmamıştır.

Yapay zekâ kullanımı raporumuzun 7.3 bölümünde belirtilmiştir.

Sunum günü ve sırası için bilgilendirme bekliyoruz.

Saygılarımızla,
Grup F
2026-12-16
