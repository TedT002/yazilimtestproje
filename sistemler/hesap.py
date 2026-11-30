"""Sistem 5: Şifre ve hesap kilitleme."""

OZEL_KARAKTERLER = "!@#$%^&"
AKTIF = "AKTIF"
GECICI_KILITLI = "GECICI_KILITLI"
KALICI_KILITLI = "KALICI_KILITLI"
MAKS_HATALI = 3
MAKS_GECICI_KILIT = 3
KILIT_SURESI_DK = 15


def sifre_gecerli_mi(sifre):
    if not isinstance(sifre, str):
        raise ValueError("Şifre metin olmalıdır")
    if not (8 <= len(sifre) < 64):
        return False
    if " " in sifre:
        return False
    buyuk = any("A" <= c <= "Z" for c in sifre)
    kucuk = any("a" <= c <= "z" for c in sifre)
    rakam = any("0" <= c <= "9" for c in sifre)
    ozel = any(c in OZEL_KARAKTERLER for c in sifre)
    return buyuk and kucuk and rakam and ozel


class HesapGiris:
    def __init__(self, dogru_sifre):
        self._dogru_sifre = dogru_sifre
        self.durum = AKTIF
        self._hatali_sayac = 0
        self._gecici_kilit_sayac = 0
        self._kilit_baslangic = None

    def giris_yap(self, sifre, zaman_dk):
        if self.durum == KALICI_KILITLI:
            return "KILITLI"
        if self.durum == GECICI_KILITLI:
            if zaman_dk - self._kilit_baslangic > KILIT_SURESI_DK:
                self.durum = AKTIF
            else:
                return "KILITLI"

        if sifre == self._dogru_sifre:
            self._hatali_sayac = 0
            return "BASARILI"

        self._hatali_sayac += 1
        if self._hatali_sayac >= MAKS_HATALI:
            self._hatali_sayac = 0
            self._gecici_kilit_sayac += 1
            if self._gecici_kilit_sayac > MAKS_GECICI_KILIT:
                self.durum = KALICI_KILITLI
            else:
                self.durum = GECICI_KILITLI
                self._kilit_baslangic = zaman_dk
        return "HATALI"

    def yonetici_ac(self):
        self.durum = AKTIF
        self._hatali_sayac = 0
        self._gecici_kilit_sayac = 0
        self._kilit_baslangic = None
