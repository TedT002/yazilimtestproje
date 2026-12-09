"""Sistem 6 — Sepet ve kupon: sepet_toplami() için pytest testleri.

Bu dosya iki bölümden oluşur:
  1. Bileşen 2'deki (docs/02_kara_kutu.md) kara kutu test durumları TD-01 – TD-75.
  2. Bileşen 3'te kod okunarak eklenen beyaz kutu testleri TD-B01 – TD-B05.

Kurallar:
  - Beklenen sonucu kod değil, gereksinimler (G1–G5) ve docs/01_test_esasi.md 1.2'deki
    varsayımlar belirler.
  - Başarısız olan testler silinmez ve "beklenen başarısız" (xfail) olarak da işaretlenmez:
    her biri bir hata kanıtıdır ve hata raporlarında (Bileşen 7) TD numarasıyla anılır.
  - Her test fonksiyonunun docstring'inde kapsadığı TD aralığı ve gereksinim, her
    parametre satırının kimliğinde (id) TD numarası yazar; `pytest -v` çıktısı bu yüzden
    rapordaki tablolarla birebir eşleşir.

Çalıştırma (repo kök klasöründe):
    pytest -v
conftest.py, sistemler/ klasörünü içe aktarma yoluna eklediği için `from sepet import ...`
doğrudan çalışır.
"""
import pytest

from sepet import sepet_toplami

# Geçersiz girdilerde beklenen sonucu işaretlemek için kullanılan sabit.
VE = ValueError


def dogrula(urunler, kupon, beklenen):
    """Ortak doğrulama: beklenen VE ise ValueError, değilse tam sayısal eşitlik aranır.

    Neden `==` (pytest.approx değil)? G5 sonucun 2 ondalığa yuvarlanmasını şart koşuyor.
    Sistem doğru yuvarlarsa round(x, 2) sonucu, 139.90 gibi bir sabitle bire bir eşit olur.
    pytest.approx kullansaydık yuvarlama hiç yapılmasa da (ör. 139.8999999) test geçerdi ve
    G5'teki olası bir hata gizlenirdi.

    Neden pytest.raises(ValueError)? Gereksinim "tüm geçersiz girdiler için ValueError"
    diyor. Sistem başka bir hata (TypeError, AttributeError) fırlatırsa bu da gereksinime
    aykırıdır; pytest.raises(ValueError) başka tür hatayı yakalamaz ve test başarısız olur.
    """
    if beklenen is VE:
        with pytest.raises(ValueError):
            sepet_toplami(urunler, kupon)
    else:
        assert sepet_toplami(urunler, kupon) == beklenen


# ---------------------------------------------------------------------------
# 2.1 Denklik payları (TD-01 – TD-22)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("urunler, kupon, beklenen", [
    pytest.param([(50.0, 2)], None, 139.90, id="TD-01"),                         # S1 U1 F1 A1 K1 T2 O1
    pytest.param([(80.0, 2), (45.0, 2)], "INDIRIM10", 264.90, id="TD-02"),       # K2 T3
    pytest.param([(120.0, 3)], "50TL", 349.90, id="TD-03"),                      # K3 T4
    pytest.param([(30.0, 2), (25.0, 2)], "KARGOBEDAVA", 110.00, id="TD-04"),     # K4
    pytest.param([(45.0, 1)], None, 84.90, id="TD-05"),                          # T1
    pytest.param([(150.0, 4)], None, 600.00, id="TD-06"),                        # T5
    pytest.param([(10.004, 1)], None, 49.90, id="TD-07"),                        # O2 (yuvarlama)
])
def test_denklik_gecerli_paylar(urunler, kupon, beklenen):
    """TD-01 – TD-07 / G1, G2, G3, G4, G5: geçerli paylar birleştirilerek denenir."""
    dogrula(urunler, kupon, beklenen)


@pytest.mark.parametrize("urunler, kupon", [
    pytest.param([], None, id="TD-08"),                    # S2 boş sepet
    pytest.param(None, None, id="TD-09"),                  # S3 liste değil
    pytest.param([(50.0,)], None, id="TD-10"),             # U2 eksik eleman
    pytest.param([(50.0, 2, 1)], None, id="TD-11"),        # U2 fazla eleman
    pytest.param([50.0], None, id="TD-12"),                # U3 çift değil
    pytest.param([(-5.0, 2)], None, id="TD-13"),           # F2 fiyat <= 0
    pytest.param([("50", 2)], None, id="TD-14"),           # F3 fiyat sayı değil
    pytest.param([(50.0, -3)], None, id="TD-15"),          # A2 adet < 1
    pytest.param([(50.0, 150)], None, id="TD-16"),         # A3 adet > 99
    pytest.param([(50.0, 2.5)], None, id="TD-17"),         # A4 adet tam sayı değil
    pytest.param([(50.0, "2")], None, id="TD-18"),         # A5 adet sayı değil
    pytest.param([(150.0, 1)], "INDIRIM20", id="TD-19"),   # K5 listede olmayan kupon
    pytest.param([(150.0, 1)], "indirim10", id="TD-20"),   # K6 harf büyüklüğü farklı (B1)
    pytest.param([(150.0, 1)], "", id="TD-21"),            # K7 boş metin (B9)
    pytest.param([(150.0, 1)], 10, id="TD-22"),            # K8 metin olmayan kupon (B9)
])
def test_denklik_gecersiz_paylar(urunler, kupon):
    """TD-08 – TD-22 / G1, G3: her testte yalnızca bir geçersiz pay vardır (hata maskeleme önlenir)."""
    dogrula(urunler, kupon, VE)


# ---------------------------------------------------------------------------
# 2.2 Sınır değer analizi (TD-23 – TD-56; TD-08 denklik payı ile ortak)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("urunler, beklenen", [
    pytest.param([(10.0, 1)], 49.90, id="TD-23"),                 # uzunluk 1
    pytest.param([(10.0, 1), (20.0, 1)], 69.90, id="TD-24"),      # uzunluk 2
])
def test_bva_sepet_uzunlugu(urunler, beklenen):
    """TD-23, TD-24 / G1, G2: sepet uzunluğu sınırı 0|1 (0 değeri TD-08'de)."""
    dogrula(urunler, None, beklenen)


@pytest.mark.parametrize("fiyat, beklenen", [
    pytest.param(-0.01, VE, id="TD-25"),
    pytest.param(0.0, VE, id="TD-26"),
    pytest.param(0.01, 39.91, id="TD-27"),
    pytest.param(0.02, 39.92, id="TD-28"),
])
def test_bva_birim_fiyat(fiyat, beklenen):
    """TD-25 – TD-28 / G1: birim fiyat alt sınırı 0|0,01 (adet 1, kuponsuz)."""
    dogrula([(fiyat, 1)], None, beklenen)


@pytest.mark.parametrize("adet, beklenen", [
    pytest.param(-1, VE, id="TD-29"),
    pytest.param(0, VE, id="TD-30"),
    pytest.param(1, 40.90, id="TD-31"),
    pytest.param(2, 41.90, id="TD-32"),
    pytest.param(98, 137.90, id="TD-33"),
    pytest.param(99, 138.90, id="TD-34"),
    pytest.param(100, VE, id="TD-35"),
    pytest.param(101, VE, id="TD-36"),
])
def test_bva_adet(adet, beklenen):
    """TD-29 – TD-36 / G1: adet sınırları 0|1 ve 99|100 (fiyat 1.0, kuponsuz)."""
    dogrula([(1.0, adet)], None, beklenen)


@pytest.mark.parametrize("ara, kupon, beklenen", [
    # KARGOBEDAVA eşiği 100
    pytest.param(99.98, "KARGOBEDAVA", 139.88, id="TD-37"),
    pytest.param(99.99, "KARGOBEDAVA", 139.89, id="TD-38"),
    pytest.param(100.00, "KARGOBEDAVA", 100.00, id="TD-39"),
    pytest.param(100.01, "KARGOBEDAVA", 100.01, id="TD-40"),
    # INDIRIM10 eşiği 200
    pytest.param(199.98, "INDIRIM10", 239.88, id="TD-41"),
    pytest.param(199.99, "INDIRIM10", 239.89, id="TD-42"),
    pytest.param(200.00, "INDIRIM10", 219.90, id="TD-43"),
    pytest.param(200.01, "INDIRIM10", 219.91, id="TD-44"),
    # 50TL eşiği 300
    pytest.param(299.98, "50TL", 339.88, id="TD-45"),
    pytest.param(299.99, "50TL", 339.89, id="TD-46"),
    pytest.param(300.00, "50TL", 289.90, id="TD-47"),
    pytest.param(300.01, "50TL", 289.91, id="TD-48"),
    # Kargo eşiği 500, kuponsuz
    pytest.param(499.98, None, 539.88, id="TD-49"),
    pytest.param(499.99, None, 539.89, id="TD-50"),
    pytest.param(500.00, None, 500.00, id="TD-51"),
    pytest.param(500.01, None, 500.01, id="TD-52"),
    # Kargo eşiği 500, INDIRIM10 ile (kargo indirim ÖNCESİ ara toplama göre, G4)
    pytest.param(499.98, "INDIRIM10", 489.88, id="TD-53"),
    pytest.param(499.99, "INDIRIM10", 489.89, id="TD-54"),
    pytest.param(500.00, "INDIRIM10", 450.00, id="TD-55"),
    pytest.param(500.01, "INDIRIM10", 450.01, id="TD-56"),
])
def test_bva_ara_toplam_esikleri(ara, kupon, beklenen):
    """TD-37 – TD-56 / G3, G4, G5: ara toplam eşikleri 100, 200, 300, 500 (tek ürün, adet 1)."""
    dogrula([(ara, 1)], kupon, beklenen)


# ---------------------------------------------------------------------------
# 2.3 Karar tablosu 1 — Kupon ve indirim (TD-57 – TD-64)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("urunler, kupon, beklenen", [
    pytest.param([(60.0, 2), (30.0, 1)], None, 189.90, id="TD-57"),               # KT1-K1
    pytest.param([(350.0, 1)], "YILBASI", VE, id="TD-58"),                         # KT1-K2
    pytest.param([(150.0, 1)], "INDIRIM10", 189.90, id="TD-59"),                   # KT1-K3
    pytest.param([(120.0, 2), (10.0, 3)], "INDIRIM10", 282.90, id="TD-60"),        # KT1-K4
    pytest.param([(250.0, 1)], "50TL", 289.90, id="TD-61"),                        # KT1-K5
    pytest.param([(200.0, 2)], "50TL", 389.90, id="TD-62"),                        # KT1-K6
    pytest.param([(80.0, 1)], "KARGOBEDAVA", 119.90, id="TD-63"),                  # KT1-K7
    pytest.param([(75.0, 2)], "KARGOBEDAVA", 150.00, id="TD-64"),                  # KT1-K8
])
def test_karar_tablosu_1_kupon(urunler, kupon, beklenen):
    """TD-57 – TD-64 / G3, G5: Karar tablosu 1'in 8 kuralının her biri için bir test."""
    dogrula(urunler, kupon, beklenen)


# ---------------------------------------------------------------------------
# 2.4 Karar tablosu 2 — Kargo (TD-65 – TD-75)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("urunler, kupon, beklenen", [
    pytest.param([(300.0, 2)], None, 600.00, id="TD-65"),                  # KT2-K1 / S1
    pytest.param([(250.0, 2)], "INDIRIM10", 450.00, id="TD-66"),           # KT2-K1 / S3
    pytest.param([(260.0, 2)], "50TL", 470.00, id="TD-67"),                # KT2-K1 / S3
    pytest.param([(550.0, 1)], "KARGOBEDAVA", 550.00, id="TD-68"),         # KT2-K1 / S5
    pytest.param([(150.0, 2)], None, 339.90, id="TD-69"),                  # KT2-K2 / S7
    pytest.param([(45.0, 2)], None, 129.90, id="TD-70"),                   # KT2-K2 / S8
    pytest.param([(120.0, 4)], "INDIRIM10", 471.90, id="TD-71"),           # KT2-K2 / S9
    pytest.param([(160.0, 3)], "50TL", 469.90, id="TD-72"),                # KT2-K2 / S9
    pytest.param([(30.0, 3)], "INDIRIM10", 129.90, id="TD-73"),            # KT2-K2 / S10
    pytest.param([(120.0, 2)], "KARGOBEDAVA", 240.00, id="TD-74"),         # KT2-K3 / S11
    pytest.param([(30.0, 3)], "KARGOBEDAVA", 129.90, id="TD-75"),          # KT2-K4 / S12
])
def test_karar_tablosu_2_kargo(urunler, kupon, beklenen):
    """TD-65 – TD-75 / G3, G4, G5: Karar tablosu 2'nin uygulanabilir 9 sütununun tamamı."""
    dogrula(urunler, kupon, beklenen)


# ---------------------------------------------------------------------------
# 3.3 Beyaz kutu: kod okunarak eklenen testler (TD-B01 – TD-B05)
# Gerekçeler docs/03_beyaz_kutu.md 3.3 tablosundadır.
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("urunler, kupon, beklenen", [
    # Satır 15'teki bileşik koşulun alt koşulları: tam sayı fiyat (B3) ve mantıksal değer.
    pytest.param([(100, 2)], None, 239.90, id="TD-B01"),
    pytest.param([(True, 5)], None, VE, id="TD-B02"),
    # Satır 17'deki bileşik koşulun "mantıksal değer" alt koşulu.
    pytest.param([(50.0, True)], None, VE, id="TD-B03"),
    # Satır 24: kupon.strip() — baştaki/sondaki boşluk silinip kupon kabul ediliyor mu?
    pytest.param([(250.0, 1)], " INDIRIM10 ", VE, id="TD-B04"),
    # Satır 11-19 döngüsü: geçerli ürünün ARDINDAN gelen geçersiz ürün de yakalanmalı.
    pytest.param([(50.0, 2), (-1.0, 1)], None, VE, id="TD-B05"),
])
def test_beyaz_kutu_ek_testler(urunler, kupon, beklenen):
    """TD-B01 – TD-B05 / G1, G3: dal kapsamasının ölçmediği bileşik koşul ve döngü durumları."""
    dogrula(urunler, kupon, beklenen)
