# Yazılım Testi Dönem Ödevi — Grup F · Sistem 6: Sepet ve Kupon

Bu repo, Yazılım Testi Mini Test Projesi kapsamında Grup F'ye atanan Sistem 6 — Sepet ve kupon (`sistemler/sepet.py`) için yürüttüğümüz test çalışmasını içerir.

Amacımız kodu düzeltmek değil; kodu gereksinimlere göre sistematik olarak test etmek, bilerek bırakılmış hataları bulmak, tekrar üretilebilir şekilde raporlamak ve kullandığımız tekniklerin ne kadar işe yaradığını değerlendirmek.

> Ödev yönergesi: [`docs/odev_yonergesi.pdf`](docs/odev_yonergesi.pdf)
>
> Sunum: [9. Sunum ve canlı gösterim](#9-sunum-ve-canlı-gösterim)

---

## 1. Test nesnesi

```python
sepet_toplami(urunler: list[tuple[float, int]], kupon: str | None = None) -> float
```

| No | Gereksinim (test esası) |
|---|---|
| G1 | Sepet boş olamaz. Her ürün `(birim fiyat, adet)` çiftidir; birim fiyat 0'dan büyük, adet 1–99 arasında bir tam sayıdır. |
| G2 | Ara toplam, birim fiyat × adet değerlerinin toplamıdır. |
| G3 | Kuponlar büyük/küçük harfe duyarlıdır. `INDIRIM10`: ara toplam en az 200 TL ise %10 indirim. `50TL`: ara toplam en az 300 TL ise 50 TL indirim. `KARGOBEDAVA`: ara toplam en az 100 TL ise kargo ücretsiz. Listede olmayan kupon `ValueError` fırlatır. Minimum tutarı sağlanmayan kupon hata vermez, yok sayılır. |
| G4 | Kargo ücreti, indirimden önceki ara toplama göre belirlenir: ara toplam 500 TL veya üzeriyse kargo 0 TL, değilse 39,90 TL. |
| G5 | Genel toplam = ara toplam − indirim + kargo; sonuç 2 ondalık basamağa yuvarlanır. |

Tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır.
Beklenen sonucu kodun ne yaptığı değil, yukarıdaki gereksinimler belirler.

Ağırlıklı teknikler: Karar tablosu ve Sınır değer analizi (BVA).
Sistemimiz durum içermediği için durum geçiş testi yerine iki ayrı kural grubu için karar tablosu yapıyoruz:
1. Kupon geçerliliği ve indirim kuralları
2. Kargo kuralları

---

## 2. Roller

| Rol | Kişi | Birincil sorumluluk | Label |
|---|---|---|---|
| Kara kutu sorumlusu | @TedT002 | Denklik payları, BVA (2 ve 3 değerli), iki karar tablosu, kapsama oranları | `kara-kutu` |
| Beyaz kutu ve otomasyon sorumlusu | @elanur-kilic | pytest testleri, ifade ve dal kapsaması ölçümü, eksik dal testleri | `beyaz-kutu` |
| Test yöneticisi | @lilahoshi | Risk analizi, keşif testi, hata raporları, raporun derlenmesi | `test-yoneticisi` |

> Her rolün ayrıntılı görev listesi için bkz. [8. Görev dağılımı](#8-görev-dağılımı-kim-ne-yapacak).
> Savunmada her soru her üyeye sorulabilir; herkes tüm bölümleri anlamalı.

---

## 3. Ne yapacağız? (Rapor bileşenleri)

| # | Bileşen | Doküman | Puan |
|---|---|---|---|
| 1 | Test esası ve test koşulları (G1–G5, belirsizlikler, izlenebilirlik tablosu) | [`docs/01_test_esasi.md`](docs/01_test_esasi.md) | 5 (6 ile birlikte) |
| 2 | Kara kutu test tasarımı (denklik payları, BVA, 2 karar tablosu) | [`docs/02_kara_kutu.md`](docs/02_kara_kutu.md) | 20 |
| 3 | Beyaz kutu testleri ve kapsama | [`docs/03_beyaz_kutu.md`](docs/03_beyaz_kutu.md) | 10 |
| 4 | Keşif testi (şartname + 30–45 dk oturum + hata tahmini) | [`docs/04_kesif_testi.md`](docs/04_kesif_testi.md) | 5 (5 ile birlikte) |
| 5 | Kullanıcı hikâyesi ve kabul kriterleri (INVEST, ≥4 Given/When/Then) | [`docs/05_kullanici_hikayesi.md`](docs/05_kullanici_hikayesi.md) | |
| 6 | Risk analizi (5–6 risk, olasılık × etki, önceliklendirme) | [`docs/06_risk_analizi.md`](docs/06_risk_analizi.md) | |
| 7 | Hata raporları ve değerlendirme | [`docs/07_hata_raporlari.md`](docs/07_hata_raporlari.md) | 20 |
| — | Sunum ve savunma (bireysel) | — | 40 |

Bileşen dokümanları Markdown olarak yazılır, 4. haftada `rapor.pdf` olarak derlenir.

---

## 4. Nasıl yapacağız?

### Takvim

| Hafta | Yapılacaklar | Milestone |
|---|---|---|
| 1 | Gereksinimleri numaralandırma, belirsizlikler, test koşulları, risk analizi taslağı | `Hafta 1` |
| 2 | Kara kutu test tasarımı (denklik payları, BVA, 2 karar tablosu) | `Hafta 2` |
| 3 | pytest testleri, kapsama ölçümü, keşif testi, kullanıcı hikâyesi, hata raporları | `Hafta 3` |
| 4 | Değerlendirme, rapor.pdf, .zip paketi, 15 dk sunum | `Hafta 4` |

### Yöntem (her test durumunun yolculuğu)

```
Gereksinim (G3) → Test koşulu (TK-07) → Test durumu (TD-21) → pytest testi → sonuç
                                                                    │
                                              başarısızsa: gereksinimi tekrar oku
                                                                    │
                                              gerçekten hata → Hata raporu (H-03)
```

- Her test durumu en az şu alanları içerir: kimlik, ilgili test koşulu, ön koşul, girdi, beklenen sonuç.
- Her pytest testinin docstring'inde TD-xx ve Gx yazar; bu, izlenebilirlik tablosuyla eşleşir.
- Bir test başarısız olduğunda önce gereksinimi yeniden okuyun: hata kodda mı, beklenen sonuçta mı?
- Her hata raporunda hatayı bulan teknik yazılır (ör. "3 değerli BVA", "karar tablosu kural 5", "keşif testi").

### Kimlik şeması

| Önek | Anlamı | Örnek |
|---|---|---|
| `G` | Gereksinim | G3 |
| `TK` | Test koşulu | TK-07 |
| `DP` | Denklik payı | DP-F2 (fiyat, geçersiz pay) |
| `TD` | Test durumu | TD-21 |
| `KT1-K` / `KT2-K` | Karar tablosu 1/2, kural no | KT1-K5 |
| `R` | Ürün riski | R2 |
| `H` | Hata raporu | H-03 |

### Git iş akışı

1. Üzerinde çalışacağın issue'yu kendine ata.
2. `main`'den branch aç: `git checkout -b issue-5-bva`
3. Çalış, commit at, push et.
4. Pull request aç; açıklamaya `Closes #5` yaz. En az bir grup arkadaşı göz atsın.
5. Merge et → issue otomatik kapanır.

---

## 5. Klasör yapısı (teslim .zip ile aynı)

```
.
├── README.md
├── conftest.py            # hocanın dosyası — DEĞİŞTİRİLMEZ
├── sistemler/             # test edilen kod — DEĞİŞTİRİLMEZ (hedef: sepet.py)
├── tests/                 # pytest testleri (test_sepet.py)
├── docs/                  # rapor bileşenleri + ödev yönergesi
├── kapsama/               # coverage HTML çıktısı
├── kanitlar/              # yürütme / hata kanıtı (terminal çıktısı, ekran görüntüsü)
└── teslim/                # rapor derleme ve .zip paketleme betikleri (pakete girmez)
```

Teslim .zip içeriği: rapor.pdf, conftest.py, sistemler/, tests/, kapsama/htmlcov/, kanitlar/.

---

## 6. Kurulum ve çalıştırma

Python 3.10+ gerekir.

```bash
pip install pytest coverage

# Testleri çalıştır
python3 -m pytest tests/ -v

# Sadece sepet.py için ifade + dal kapsaması
python3 -m coverage run --branch --include=sistemler/sepet.py -m pytest tests/
python3 -m coverage report -m
python3 -m coverage html -d kapsama/htmlcov
```

`coverage report -m` çıktısında `Missing` kapsanmayan satırları, `BrPart` kısmen kapsanan dalları gösterir.

Rapor ve teslim paketi (python-markdown ve PDF için Chromium/Chrome gerekir):

```bash
pip install markdown
python3 teslim/rapor_derle.py     # docs/01–07 -> teslim/rapor.md, rapor.html, rapor.pdf
python3 teslim/paket_hazirla.py   # teslim/GrupF_Sistem6.zip; açıp pytest ile doğrular (10 başarısız, 76 geçti)
```

---

## 7. Kurallar

- `sistemler/` altındaki kod değiştirilmez ve düzeltilmez. Hataları bulmak ve raporlamak işimiz.
- Belirsizlikleri fark edip varsayımımızı yazmak bir değerlendirme ölçütüdür, eksiklik değildir.
- Yapay zekâ kullanımı raporda bir paragrafla belirtilecek (hangi araçla ne yapıldı). Tüm tasarım kararlarını savunmada biz açıklayacağız.
- Başka grupların rapor/testlerinden alıntı yapılmaz (kopya sayılır). Bu yüzden repo private.

---

## 8. Görev dağılımı: kim ne yapacak?

### Kara kutu sorumlusu — @TedT002

Görevi, kodun içine bakmadan yalnızca G1–G5 gereksinimlerinden test durumları türetmek. Raporun en çok puan getiren bölümü (20 puan) buradan çıkıyor.

- #2 Test koşullarını (TK-xx) G1–G5'ten türetmek ve izlenebilirlik tablosunu kurmak: her gereksinim hangi test koşuluna, her test koşulu hangi test durumuna bağlı. → `docs/01_test_esasi.md`
- #4 Denklik payları: sepet, ürün, birim fiyat, adet, kupon ve ara toplam için geçerli ve geçersiz payları çıkarmak, her paya en az bir test durumu yazmak ve denklik payı kapsama oranını hesaplamak. → `docs/02_kara_kutu.md`
- #5 Sınır değer analizi: fiyat (0), adet (1 ve 99) ve ara toplam eşikleri (100 / 200 / 300 / 500) için hem 2 değerli hem 3 değerli BVA tablolarını hazırlamak; iki yöntemin farkını bir örnekle göstermek.
- #6 Karar tablosu 1 (kupon ve indirim): koşulları ve eylemleri belirlemek, önce tam tabloyu sonra sadeleştirilmiş tabloyu çıkarmak, hangi sütunların neden birleştirildiğini açıklamak.
- #7 Karar tablosu 2 (kargo): aynı adımlar kargo kuralları için.
- Çıkan test durumlarını (TD-xx) beyaz kutu sorumlusuna pytest'e çevrilmesi için iletmek.
- #18 Testler çalıştıktan sonra değerlendirmedeki kara kutu katkı tablosunu doldurmak (→ `docs/07_hata_raporlari.md` 7.2.1); canlı görev, sunum ve savunma için hazırlanmak (→ `docs/hazirlik_kara_kutu.md`, rapora girmez).

### Beyaz kutu ve otomasyon sorumlusu — @elanur-kilic

Görevi, kara kutu test durumlarını çalışan testlere dönüştürmek ve kodun içine bakarak eksik kalan dalları kapatmak.

- #8 Kara kutu test durumlarını `tests/test_sepet.py` içinde pytest testi olarak yazmak. Her testin docstring'inde TD-xx ve Gx kimliği yer almalı; beklenen sonuç koddan değil gereksinimden gelir.
- #9 `coverage` ile `sistemler/sepet.py` için ifade ve dal kapsamasını ölçmek, kapsanmayan satırlar ve dallar için ek testler yazmak, ölçümü tekrarlamak. HTML çıktısını `kapsama/htmlcov` altına, terminal çıktılarını `kanitlar/` altına koymak. → `docs/03_beyaz_kutu.md`
- Başarısız olan testleri test yöneticisine bildirmek; hata gerçekten koddaysa hata raporuna dönüşür.

### Test yöneticisi — @lilahoshi

Görevi, çalışmanın çerçevesini çizmek, riskleri ve keşif testini yönetmek, bulunan hataları raporlamak ve raporu bir araya getirmek.

- #1 Gereksinimleri G1–G5 olarak numaralandırmak, belirsizlikleri ve bunlar için yaptığımız varsayımları yazmak. → `docs/01_test_esasi.md`
- #3 5–6 ürün riski çıkarmak, olasılık × etki ile puanlamak ve test önceliğine nasıl yansıdığını açıklamak. → `docs/06_risk_analizi.md`
- #10 Keşif testi şartnamesini yazmak, 30–45 dakikalık oturumu yürütmek ve notlarını almak; hata tahmini (error guessing) listesini hazırlamak. → `docs/04_kesif_testi.md`
- #11 INVEST'e uyan bir kullanıcı hikâyesi ve en az 4 Given/When/Then kabul kriteri yazmak. → `docs/05_kullanici_hikayesi.md`
- #12 Bulunan her hata için tekrar üretilebilir hata raporu (H-xx) yazmak: adımlar, beklenen ve gerçekleşen sonuç, kanıt, hatayı bulan teknik. → `docs/07_hata_raporlari.md`
- #14 Bileşen dokümanlarını `rapor.pdf` olarak derlemek ve teslim .zip paketini hazırlamak.

### Hepimiz

- #13 Değerlendirme bölümü (hangi teknik hangi hatayı buldu, ne işe yaradı) ve yapay zekâ kullanım beyanı.
- #15 15 dakikalık sunumu hazırlamak ve canlı görev provası yapmak. Savunmada her soru her üyeye sorulabileceği için herkes diğer rollerin bölümlerini de okuyup anlamalı.

---

## 9. Sunum ve canlı gösterim

Sunum bu bölüm üzerinden, yukarıdan aşağıya anlatılır. Toplam süre 15 dakikadır.

| Süre | Bölüm | Konuşmacı |
|---|---|---|
| 0:00–0:30 | [9.1 Ürün tanıtımı](#91-ürün-tanıtımı) | @TedT002 |
| 0:30–2:00 | [9.2 Kara kutu](#92-kara-kutu) | @TedT002 |
| 2:00–4:00 | [9.3 Beyaz kutu ve otomasyon](#93-beyaz-kutu-ve-otomasyon) | @elanur-kilic |
| 4:00–6:00 | [9.4 Test yöneticisi](#94-test-yöneticisi) | @lilahoshi |
| 6:00–10:00 | [9.5 Canlı görev](#95-canlı-görev) | Seçilen üye |
| 10:00–15:00 | [9.6 Soru-cevap için komutlar](#96-soru-cevap-için-komutlar) | Herkes |

Özet: 75 kara kutu + 5 beyaz kutu testi, 10'u başarısız; keşif testiyle birlikte toplam 9 hata raporu.

### 9.1 Ürün tanıtımı

Konuşmacı: @TedT002

`sepet_toplami`, bir alışveriş sepetinin ödenecek toplamını hesaplar: ürünleri toplar, kuponu uygular, kargoyu ekler.

| Kural | Koşul | Sonuç |
|---|---|---|
| `INDIRIM10` | Ara toplam en az 200 TL | %10 indirim |
| `50TL` | Ara toplam en az 300 TL | 50 TL indirim |
| `KARGOBEDAVA` | Ara toplam en az 100 TL | Kargo ücretsiz |
| Kargo | İndirimden önceki ara toplam 500 TL ve üzeri | 0 TL, değilse 39,90 TL |

Örnek: 250 TL'lik sepet ve `INDIRIM10` → 250 − 25 + 39,90 = 264,90 TL.

- Geçersiz her girdi `ValueError` vermelidir.
- Kodu düzeltmedik. Beklenen sonucu gereksinimlerden çıkardık, kodun verdiği sonuçla karşılaştırdık.

### 9.2 Kara kutu

Konuşmacı: @TedT002 · Ayrıntı: [`docs/02_kara_kutu.md`](docs/02_kara_kutu.md)

| Teknik | Ne yaptık? | Test | Bulunan hatalar |
|---|---|---|---|
| Denklik payları | 7 girdi, 29 pay, kapsama 29/29 | 22 | H-05, H-06 |
| 2 değerli BVA | Fiyat, adet ve 100 / 200 / 300 / 500 TL eşikleri, adım 1 kuruş | 18 değer | H-01, H-02, H-03, H-04 |
| 3 değerli BVA (ek) | Aynı sınırların öbür komşuları | 17 değer | Yeni hata yok |
| Karar tablosu 1 (kupon) | 20 sütun → 8 kural | 8 | Yok |
| Karar tablosu 2 (kargo) | 12 sütun, 3'ü olanaksız → 4 kural | 11 | H-01 |

Bir değer (TD-08) hem denklik payı hem BVA'da sayılır; toplam 75 test durumudur.

1. Denklik payları: geçersiz payları tek tek denedik, çünkü iki geçersiz değer birlikte verilirse biri diğerini gizler (hata maskeleme).
2. BVA en verimli teknikti. Gereksinim "en az 200 TL" diyor, ama tam 200 TL'de indirim uygulanmıyor:

| Ara toplam, `INDIRIM10` | Beklenen | Gerçekleşen |
|---|---|---|
| 199,99 | 239,89 | 239,89 |
| 200,00 | 219,90 | 239,90 (H-02) |
| 200,01 | 219,91 | 219,91 |

3. Karar tablosu 2: kargo indirimden önceki tutara bakmalı. 500 TL ve `INDIRIM10` için beklenen 450,00, gerçekleşen 489,90 (H-01). Birleştirilen sütunları da ayrı test ettiğimiz için bu tabloda yakalandı.
4. İşe yaramayanlar: karar tablosu 1 hata bulmadı, çünkü seçilen değerler eşikten uzaktı. 3 değerli BVA'nın 17 ek değeri yeni hata getirmedi. Boşluklu kupon modelimizde hiç yoktu.

Canlı gösterim:

```bash
python3 -m pytest tests/ -q --tb=short -k "TD-43"
```

Ekranda `assert 239.9 == 219.9` görünür: solda kodun sonucu, sağda gereksinimin beklediği sonuç.

### 9.3 Beyaz kutu ve otomasyon

Konuşmacı: @elanur-kilic · Ayrıntı: [`docs/03_beyaz_kutu.md`](docs/03_beyaz_kutu.md)

| Çalıştırma | Test | Geçen | Başarısız | İfade kapsaması | Dal kapsaması |
|---|---|---|---|---|---|
| Kara kutu testleri | 75 | 66 | 9 | 36/36 | 28/28 |
| 5 ek beyaz kutu testiyle | 80 | 70 | 10 | 36/36 | 28/28 |
| Yalnızca geçen 13 test | 13 | 13 | 0 | 36/36 | 28/28 |

1. Kara kutu test durumlarını pytest'e çevirdik. Her testin kimliği TD numarasıdır; rapordaki tabloyla birebir eşleşir.
2. Başarısız testleri silmedik ve `xfail` ile gizlemedik, çünkü her biri hata kanıtıdır. Sonuçları `==` ile karşılaştırdık; `approx` yuvarlama hatasını gizleyebilirdi.
3. İlk ölçümde dal kapsaması zaten %100'dü. Kodu okuyup dal kapsamasının göstermediği yerler için 5 test daha yazdık. TD-B04 yeni bir hata buldu: `" INDIRIM10 "` boşluklarına rağmen kabul ediliyor (H-08).
4. Ana ders: yalnızca geçen 13 testle de %100 dal kapsamasına ulaşılıyor. Kapsama kodun çalıştığını gösterir, sonucun doğru olduğunu göstermez.
5. İşe yaramayan: dal kapsaması ölçümünün kendisi hiçbir hata bulmadı.

Canlı gösterim (kapsama ölçümü, ardından tarayıcıda `kapsama/htmlcov/index.html`):

```bash
python3 -m coverage run --branch --include=sistemler/sepet.py -m pytest tests/ -q --tb=no
python3 -m coverage report -m
```

13 testlik ölçümün kanıtı: [`kanitlar/03`](kanitlar/03_pytest_altkume_yalniz_gecen_13_test.txt) ve [`kanitlar/04`](kanitlar/04_coverage_altkume_yuzde_100_dal.txt).

### 9.4 Test yöneticisi

Konuşmacı: @lilahoshi · Ayrıntı: [`docs/06_risk_analizi.md`](docs/06_risk_analizi.md), [`docs/04_kesif_testi.md`](docs/04_kesif_testi.md), [`docs/05_kullanici_hikayesi.md`](docs/05_kullanici_hikayesi.md), [`docs/07_hata_raporlari.md`](docs/07_hata_raporlari.md)

Risk analizi:

| Risk | Olasılık × etki | Çıkan hatalar |
|---|---|---|
| R1 Eşik karşılaştırma hatası | 5 × 4 = 20 | H-02 |
| R2 Kargonun yanlış tutara göre hesaplanması | 4 × 4 = 16 | H-01 |
| R3 Geçersiz girdinin kabulü | 4 × 3 = 12 | H-03, H-04, H-07 |
| R4 Kupon harf duyarlılığı | 3 × 3 = 9 | H-05 |
| R5 Yanlış hata türü | 4 × 2 = 8 | H-06 |
| R6 Yuvarlama ve kayan nokta | 3 × 2 = 6 | H-09 |

1. R1 ve R2 toplam riskin %51'i olduğu için 75 test durumunun 34'ünü bu ikisine ayırdık. En önemli iki hata da burada çıktı.
2. Keşif testi: kara kutu modelinin dışındaki girdileri 35 dakikalık oturumda denedik. H-07 ve H-09 yalnızca burada bulundu.
3. Kullanıcı hikâyesi: kupon uygulama, 6 Given/When/Then kabul kriteri. Her kriter en az bir test durumuna bağlı.

Hata raporları:

| Hata | Önem | Beklenen → gerçekleşen | Bulan teknik |
|---|---|---|---|
| H-01 Kargo indirim sonrası tutara bakıyor | Yüksek | 450,00 → 489,90 | BVA, karar tablosu 2 |
| H-02 `INDIRIM10` tam 200 TL'de uygulanmıyor | Yüksek | 219,90 → 239,90 | BVA |
| H-03 Fiyat 0 kabul ediliyor | Orta | `ValueError` → 39,90 | BVA |
| H-04 Adet 0 kabul ediliyor | Orta | `ValueError` → 39,90 | BVA |
| H-05 `indirim10` kabul ediliyor | Orta | `ValueError` → 189,90 | Denklik payı |
| H-06 Metin olmayan kupon | Düşük | `ValueError` → `AttributeError` | Denklik payı |
| H-07 `NaN` fiyat kabul ediliyor | Orta | `ValueError` → `nan` | Keşif |
| H-08 Kupondaki boşluklar kırpılıyor | Düşük | `ValueError` → 264,90 | Beyaz kutu ek testi |
| H-09 Çok satırlı sepette kayan nokta birikimi | Düşük | 100,00 → 139,90 | Keşif |

Keşif testi H-01 – H-06 ve H-08'i de gördü; tabloda ilk bulan teknik yazılıdır.

4. Bir dahaki sefere: kupon yazım farklarını ve `NaN` gibi değerleri kara kutu modeline baştan ekler, belirsizlikleri ürün sahibine erken sorardık.

Canlı gösterim: 9.6'daki Python örneklerinden H-07 ve H-09.

### 9.5 Canlı görev

Öğretim elemanı bir gereksinimi değiştirir. Kod değiştirilmez; etkilenenler şu sırayla anlatılır:

1. Gereksinim: hangi G değişti, başka bir G'yi etkiliyor mu?
2. Test koşulu: hangi TK'nin metni değişir?
3. Denklik payları: hangi payın sınırı kayar, yeni pay doğar mı?
4. Sınır değerleri: yeni 2 değerli ve 3 değerli değerler neler?
5. Karar tablosu: aralıklar ve sütun sayısı değişir mi?
6. Test durumları: hangi TD'nin beklenen sonucu değişir, hangi yeni TD eklenir?

| Örnek değişiklik | Yeni sınırlar (3 değerli) | Beklenen sonucu değişen TD'ler |
|---|---|---|
| `INDIRIM10` eşiği 200 → 250 | 249,98 / 249,99 / 250,00 / 250,01 | TD-43, TD-44 |
| `50TL` eşiği 300 → 250 | 249,98 / 249,99 / 250,00 / 250,01 | TD-45, TD-46, TD-61 |
| Ücretsiz kargo eşiği 500 → 400 | 399,98 / 399,99 / 400,00 / 400,01 | TD-49, 50, 53, 54, 62, 71, 72 |
| Adet üst sınırı 99 → 50 | 49 / 50 / 51 / 52 | TD-33, TD-34 |
| Kargo indirim sonrası tutara göre | İndirim sonrası 500 TL | TD-55, TD-56, TD-66, TD-67 |

12 senaryonun tamamı: [`docs/hazirlik_kara_kutu.md`](docs/hazirlik_kara_kutu.md) 2.2.

### 9.6 Soru-cevap için komutlar

Komutlar repo kökünde çalıştırılır. Başarısız testler beklenen sonuçtur.

```bash
# Tüm testler: 10 başarısız, 76 geçti (6'sı test_ornek.py örnek testi)
python3 -m pytest tests/ -q --tb=no

# Tek teknik
python3 -m pytest tests/ -q --tb=no -k bva
```

| `-k` değeri | Başarısız | Geçen |
|---|---|---|
| `denklik` | 2 | 20 |
| `bva` | 5 | 29 |
| `karar_tablosu_1` | 0 | 8 |
| `karar_tablosu_2` | 2 | 9 |
| `beyaz_kutu` | 1 | 4 |

Tek bir girdiyi elle denemek için `cd sistemler && python3`:

```python
from sepet import sepet_toplami as s
s([(500.0, 1)], 'INDIRIM10')            # H-01: 489.9, beklenen 450.00
s([(200.0, 1)], 'INDIRIM10')            # H-02: 239.9, beklenen 219.90
s([(float('nan'), 1)])                  # H-07: nan, beklenen ValueError
s([(0.10, 1)] * 1000, 'KARGOBEDAVA')    # H-09: 139.9, beklenen 100.00
```

Soru ve cevap notları: [kara kutu](docs/hazirlik_kara_kutu.md), [beyaz kutu](docs/hazirlik_beyaz_kutu.md), [test yöneticisi](docs/hazirlik_test_yoneticisi.md).

### 9.7 Sunumdan önce

- [ ] `git pull` yapıldı, tüm testler bir kez çalıştırıldı (10 başarısız, 76 geçti)
- [ ] Bu sayfa GitHub'da açık, giriş yapılmış (repo private)
- [ ] Terminal repo kökünde açık, yazı tipi büyütüldü
- [ ] `kapsama/htmlcov/index.html` tarayıcıda açık
- [ ] `rapor.pdf` bilgisayarda hazır
- [ ] Her üye kendi hazırlık notunu ve diğer iki bölümün ana sayılarını okudu
