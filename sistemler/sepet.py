"""Sistem 6: Sepet ve kupon."""

KARGO_UCRETI = 39.90
UCRETSIZ_KARGO_SINIRI = 500


def sepet_toplami(urunler, kupon=None):
    if not isinstance(urunler, list) or len(urunler) == 0:
        raise ValueError("Sepet boş olamaz")
    ara_toplam = 0
    for urun in urunler:
        if not isinstance(urun, tuple) or len(urun) != 2:
            raise ValueError("Her ürün (fiyat, adet) çifti olmalıdır")
        fiyat, adet = urun
        if isinstance(fiyat, bool) or not isinstance(fiyat, (int, float)) or fiyat < 0:
            raise ValueError("Birim fiyat 0'dan büyük olmalıdır")
        if isinstance(adet, bool) or not isinstance(adet, int) or not (0 <= adet <= 99):
            raise ValueError("Adet 1-99 aralığında olmalıdır")
        ara_toplam += fiyat * adet

    indirim = 0
    kargo_bedava = False
    if kupon is not None:
        kupon = kupon.strip().upper()

    if kupon is None:
        pass
    elif kupon == "INDIRIM10":
        if ara_toplam > 200:
            indirim = ara_toplam * 0.10
    elif kupon == "50TL":
        if ara_toplam >= 300:
            indirim = 50
    elif kupon == "KARGOBEDAVA":
        if ara_toplam >= 100:
            kargo_bedava = True
    else:
        raise ValueError("Geçersiz kupon")

    indirimli = ara_toplam - indirim
    if kargo_bedava or indirimli >= UCRETSIZ_KARGO_SINIRI:
        kargo = 0
    else:
        kargo = KARGO_UCRETI
    return round(indirimli + kargo, 2)
