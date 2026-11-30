"""Sistem 1: Kargo ücreti hesaplayıcı."""
UYELIKLER = ("standart", "gold", "premium")
INDIRIM_CARPANI = {"standart": 1.00, "gold": 0.90, "premium": 0.80}


def kargo_ucreti(agirlik_kg, mesafe_km, uyelik):
    if isinstance(agirlik_kg, bool) or not isinstance(agirlik_kg, (int, float)):
        raise ValueError("Ağırlık sayı olmalıdır")
    if not (0 < agirlik_kg <= 30):
        raise ValueError("Ağırlık 0-30 kg aralığında olmalıdır")
    if isinstance(mesafe_km, bool) or not isinstance(mesafe_km, (int, float)):
        raise ValueError("Mesafe tam sayı olmalıdır")
    if not (1 <= mesafe_km <= 2000):
        raise ValueError("Mesafe 1-2000 km aralığında olmalıdır")
    if uyelik not in UYELIKLER:
        raise ValueError("Geçersiz üyelik tipi")

    if uyelik == "premium" and agirlik_kg <= 5 and mesafe_km <= 100:
        return 0.0

    if agirlik_kg <= 1:
        temel = 40
    elif agirlik_kg < 5:
        temel = 60
    elif agirlik_kg <= 10:
        temel = 90
    else:
        temel = 90 + 8 * int(agirlik_kg - 10)

    ucret = temel
    if mesafe_km <= 100:
        ucret *= 1.00
        ucret *= INDIRIM_CARPANI[uyelik]
    elif mesafe_km < 500:
        ucret *= 1.25
        ucret *= INDIRIM_CARPANI[uyelik]
    else:
        ucret *= 1.50
    return round(ucret, 2)
