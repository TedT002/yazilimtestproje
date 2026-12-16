# Yazılım Testi Dönem Ödevi — Grup F · Sistem 6: Sepet ve Kupon

Bu repo, Yazılım Testi Mini Test Projesi kapsamında Grup F'ye atanan Sistem 6 — Sepet ve kupon (`sistemler/sepet.py`) için yürüttüğümüz test çalışmasını içerir.

Amacımız kodu düzeltmek değil; kodu gereksinimlere göre sistematik olarak test etmek, bilerek bırakılmış hataları bulmak, tekrar üretilebilir şekilde raporlamak ve kullandığımız tekniklerin ne kadar işe yaradığını değerlendirmek.

> Ödev yönergesi: [`docs/odev_yonergesi.pdf`](docs/odev_yonergesi.pdf)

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
pytest -v

# Sadece sepet.py için ifade + dal kapsaması
coverage run --branch --include=sistemler/sepet.py -m pytest
coverage report -m
coverage html -d kapsama/htmlcov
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
