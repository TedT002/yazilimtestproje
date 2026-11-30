"""Sistem 4: Sinema bileti fiyatı."""

GUNLER = ("pazartesi", "sali", "carsamba", "persembe", "cuma", "cumartesi", "pazar")
HAFTA_SONU = ("cumartesi", "pazar")


def bilet_fiyati(yas, gun, seans_saati, ogrenci):
    if isinstance(yas, bool) or not isinstance(yas, int) or not (0 <= yas <= 120):
        raise ValueError("Yaş 0-120 aralığında tam sayı olmalıdır")
    if gun not in GUNLER:
        raise ValueError("Geçersiz gün")
    if isinstance(seans_saati, bool) or not isinstance(seans_saati, int) or not (10 <= seans_saati <= 23):
        raise ValueError("Seans saati 10-23 aralığında olmalıdır")
    if not isinstance(ogrenci, bool):
        raise ValueError("Öğrenci bilgisi True/False olmalıdır")

    if gun == "carsamba":
        return 100

    if ogrenci and yas < 25:
        fiyat = 150
    elif yas < 12:
        fiyat = 120
    elif yas > 65:
        fiyat = 130
    else:
        fiyat = 200

    if gun in HAFTA_SONU:
        fiyat += 30
    if seans_saati <= 13:
        fiyat -= 20
    return fiyat
