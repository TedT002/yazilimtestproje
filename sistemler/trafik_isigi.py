"""Sistem 8: Trafik ışığı denetleyicisi."""

KIRMIZI = "KIRMIZI"
KIRMIZI_SARI = "KIRMIZI_SARI"
YESIL = "YESIL"
SARI = "SARI"
YANIP_SONEN_SARI = "YANIP_SONEN_SARI"

DONGU = {
    KIRMIZI: KIRMIZI_SARI,
    KIRMIZI_SARI: YESIL,
    YESIL: SARI,
    SARI: KIRMIZI,
    YANIP_SONEN_SARI: KIRMIZI,
}


class TrafikIsigi:
    def __init__(self):
        self.durum = KIRMIZI
        self._yaya_bekliyor = False

    def zaman_doldu(self):
        self.durum = DONGU[self.durum]
        if self.durum == YESIL and self._yaya_bekliyor:
            self._yaya_bekliyor = False
            self.durum = SARI
        return self.durum

    def yaya_butonu(self):
        if self.durum == YESIL:
            self.durum = SARI
        elif self.durum == KIRMIZI_SARI:
            self.durum = YESIL
        elif self.durum == SARI:
            self.durum = KIRMIZI
        elif self.durum == KIRMIZI:
            self._yaya_bekliyor = True
        return self.durum

    def ariza(self):
        self.durum = YANIP_SONEN_SARI
        return self.durum

    def onar(self):
        self.durum = KIRMIZI
        return self.durum
