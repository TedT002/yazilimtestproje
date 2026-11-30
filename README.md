# Yazılım Testi Dönem Ödevi — Grup F · Sistem 6: Sepet ve Kupon

Bu repo, **Yazılım Testi Mini Test Projesi** kapsamında Grup F'ye atanan **Sistem 6 — Sepet ve kupon (`sistemler/sepet.py`)** için yürüttüğümüz test çalışmasını içerir.

Amacımız kodu düzeltmek **değil**; kodu gereksinimlere göre sistematik olarak test etmek, bilerek bırakılmış hataları **bulmak**, **tekrar üretilebilir şekilde raporlamak** ve kullandığımız tekniklerin ne kadar işe yaradığını değerlendirmek.

> Ödev yönergesi: [`docs/odev_yonergesi.pdf`](docs/odev_yonergesi.pdf)

---

## 1. Test nesnesi

```python
sepet_toplami(urunler: list[tuple[float, int]], kupon: str | None = None) -> float
```

| No | Gereksinim (test esası) |
|---|---|
| **G1** | Sepet boş olamaz. Her ürün `(birim fiyat, adet)` çiftidir; birim fiyat **0'dan büyük**, adet **1–99** arasında bir tam sayıdır. |
| **G2** | Ara toplam, birim fiyat × adet değerlerinin toplamıdır. |
| **G3** | Kuponlar **büyük/küçük harfe duyarlıdır**. `INDIRIM10`: ara toplam en az 200 TL ise %10 indirim. `50TL`: ara toplam en az 300 TL ise 50 TL indirim. `KARGOBEDAVA`: ara toplam en az 100 TL ise kargo ücretsiz. Listede olmayan kupon `ValueError` fırlatır. Minimum tutarı sağlanmayan kupon hata vermez, yok sayılır. |
| **G4** | Kargo ücreti, **indirimden önceki ara toplama** göre belirlenir: ara toplam 500 TL veya üzeriyse kargo 0 TL, değilse 39,90 TL. |
| **G5** | Genel toplam = ara toplam − indirim + kargo; sonuç 2 ondalık basamağa yuvarlanır. |

Tüm geçersiz girdiler için sistem `ValueError` fırlatmalıdır.
**Beklenen sonucu kodun ne yaptığı değil, yukarıdaki gereksinimler belirler.**

Ağırlıklı teknikler: **Karar tablosu** ve **Sınır değer analizi (BVA)**.
Sistemimiz durum içermediği için durum geçiş testi yerine **iki ayrı kural grubu için karar tablosu** yapıyoruz:
1. Kupon geçerliliği ve indirim kuralları
2. Kargo kuralları

---

## 2. Roller

| Rol | Birincil sorumluluk | Label |
|---|---|---|
| Kara kutu sorumlusu | Denklik payları, BVA (2 ve 3 değerli), iki karar tablosu, kapsama oranları | `kara-kutu` |
| Beyaz kutu ve otomasyon sorumlusu | pytest testleri, ifade ve dal kapsaması ölçümü, eksik dal testleri | `beyaz-kutu` |
| Test yöneticisi | Risk analizi, keşif testi, hata raporları, raporun derlenmesi | `test-yoneticisi` |

> Rol dağılımı netleşince bu tabloya isimler eklenecek ve issue'lar kişilere atanacak.
> Savunmada **her soru her üyeye** sorulabilir; herkes tüm bölümleri anlamalı.

---

## 3. Ne yapacağız? (Rapor bileşenleri)

| # | Bileşen | Doküman | Puan |
|---|---|---|---|
| 1 | Test esası ve test koşulları (G1–G5, belirsizlikler, izlenebilirlik tablosu) | [`docs/01_test_esasi.md`](docs/01_test_esasi.md) | 5 (6 ile birlikte) |
| 2 | Kara kutu test tasarımı (denklik payları, BVA, 2 karar tablosu) | [`docs/02_kara_kutu.md`](docs/02_kara_kutu.md) | **20** |
| 3 | Beyaz kutu testleri ve kapsama | [`docs/03_beyaz_kutu.md`](docs/03_beyaz_kutu.md) | 10 |
| 4 | Keşif testi (şartname + 30–45 dk oturum + hata tahmini) | [`docs/04_kesif_testi.md`](docs/04_kesif_testi.md) | 5 (5 ile birlikte) |
| 5 | Kullanıcı hikâyesi ve kabul kriterleri (INVEST, ≥4 Given/When/Then) | [`docs/05_kullanici_hikayesi.md`](docs/05_kullanici_hikayesi.md) | |
| 6 | Risk analizi (5–6 risk, olasılık × etki, önceliklendirme) | [`docs/06_risk_analizi.md`](docs/06_risk_analizi.md) | |
| 7 | Hata raporları ve değerlendirme | [`docs/07_hata_raporlari.md`](docs/07_hata_raporlari.md) | **20** |
| — | Sunum ve savunma (bireysel) | — | **40** |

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

- Her test durumu en az şu alanları içerir: **kimlik, ilgili test koşulu, ön koşul, girdi, beklenen sonuç**.
- Her pytest testinin docstring'inde **TD-xx ve Gx** yazar; bu, izlenebilirlik tablosuyla eşleşir.
- Bir test başarısız olduğunda önce gereksinimi yeniden okuyun: hata kodda mı, beklenen sonuçta mı?
- Her hata raporunda **hatayı bulan teknik** yazılır (ör. "3 değerli BVA", "karar tablosu kural 5", "keşif testi").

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
└── kanitlar/              # yürütme / hata kanıtı (terminal çıktısı, ekran görüntüsü)
```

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

---

## 7. Kurallar

- **`sistemler/` altındaki kod değiştirilmez ve düzeltilmez.** Hataları bulmak ve raporlamak işimiz.
- **Belirsizlikleri** fark edip varsayımımızı yazmak bir değerlendirme ölçütüdür, eksiklik değildir.
- **Yapay zekâ kullanımı** raporda bir paragrafla belirtilecek (hangi araçla ne yapıldı). Tüm tasarım kararlarını savunmada biz açıklayacağız.
- Başka grupların rapor/testlerinden alıntı yapılmaz (kopya sayılır). Bu yüzden repo **private**.
