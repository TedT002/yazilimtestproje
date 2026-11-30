"""Sistem 2: Kütüphane gecikme cezası."""

UYE_TIPLERI = ("ogrenci", "akademisyen")
KITAP_TURLERI = ("normal", "kisa_sureli")
ILK_DONEM_GUN = 7
ILK_DONEM_UCRET = 2
SONRAKI_UCRET = 5
TAVAN = 200
ODUNC_LIMITI = {"ogrenci": 5, "akademisyen": 10}
BORC_SINIRI = 50


def gecikme_cezasi(gecikme_gun, uye_tipi, kitap_turu):
    if isinstance(gecikme_gun, bool) or not isinstance(gecikme_gun, int):
        raise ValueError("Gecikme günü tam sayı olmalıdır")
    if gecikme_gun < 0:
        raise ValueError("Gecikme günü negatif olamaz")
    if uye_tipi not in UYE_TIPLERI:
        raise ValueError("Geçersiz üye tipi")
    if kitap_turu not in KITAP_TURLERI:
        raise ValueError("Geçersiz kitap türü")

    if gecikme_gun <= ILK_DONEM_GUN:
        ceza = gecikme_gun * ILK_DONEM_UCRET
    else:
        ceza = (ILK_DONEM_GUN * ILK_DONEM_UCRET
                + (gecikme_gun - (ILK_DONEM_GUN + 1)) * SONRAKI_UCRET)

    if kitap_turu == "kisa_sureli" and uye_tipi == "ogrenci":
        ceza *= 2
    ceza = min(ceza, TAVAN)
    if uye_tipi == "akademisyen":
        ceza //= 2
    return float(round(ceza, 2))


def odunc_alabilir_mi(uye_tipi, mevcut_odunc, borc_tl):
    if uye_tipi not in UYE_TIPLERI:
        raise ValueError("Geçersiz üye tipi")
    if isinstance(mevcut_odunc, bool) or not isinstance(mevcut_odunc, int) or mevcut_odunc < 0:
        raise ValueError("Ödünç sayısı negatif olmayan tam sayı olmalıdır")
    if isinstance(borc_tl, bool) or not isinstance(borc_tl, (int, float)) or borc_tl < 0:
        raise ValueError("Borç negatif olamaz")

    if borc_tl > BORC_SINIRI:
        return False
    return mevcut_odunc <= ODUNC_LIMITI[uye_tipi]
