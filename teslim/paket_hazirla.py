#!/usr/bin/env python3
"""Teslim .zip paketini hazırlar ve doğrular (issue #14).

Kullanım (proje kökünden):
    python3 teslim/rapor_derle.py      # önce rapor.pdf üretilir
    python3 teslim/paket_hazirla.py    # GrupF_Sistem6.zip + doğrulama

Paket içeriği (yönergedeki teslim düzeni):
    rapor.pdf, conftest.py, sistemler/, tests/, kapsama/htmlcov/, kanitlar/

Neden doğrulama yapılıyor: Öğretim elemanı paketi açıp doğrudan pytest çalıştıracak.
Bu yüzden zip ayrı bir geçici dizine açılır, orada "python3 -m pytest" koşturulur ve
sonuç repodaki çalıştırmayla aynı mı diye bakılır. Ayrıca:
  - sistemler/ ve conftest.py'nin zip'teki kopyası git'teki sürümle bayt bayt aynı olmalı
    (ödev, sistem kodunun değiştirilmemesini şart koşar);
  - açılmış içerikte kişisel mutlak yol ("/home/") geçmemeli.
Herhangi bir kontrol başarısız olursa çıkış kodu 1 olur.
"""
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

# ---------------------------------------------------------------------------
# YAPILANDIRMA
# ---------------------------------------------------------------------------
BURASI = Path(__file__).resolve().parent          # teslim/
KOK = BURASI.parent                               # proje kökü
ZIP_YOL = BURASI / "GrupF_Sistem6.zip"
PDF_YOL = BURASI / "rapor.pdf"

# (kaynak, zip içindeki yol). Klasörler özyinelemeli eklenir.
ICERIK = [
    (PDF_YOL, "rapor.pdf"),
    (KOK / "conftest.py", "conftest.py"),
    (KOK / "sistemler", "sistemler"),
    (KOK / "tests", "tests"),
    (KOK / "kapsama" / "htmlcov", "kapsama/htmlcov"),
    (KOK / "kanitlar", "kanitlar"),
]
DEGISMEMELI = ["conftest.py", "sistemler"]        # git HEAD ile aynı olmalı
YASAKLI = ["/home/"]
# ---------------------------------------------------------------------------

# Önbellek ve ara dosyalar pakete girmez.
HARIC = re.compile(r"(__pycache__|\.pyc$|\.coverage|\.pytest_cache|\.gitkeep$)")
OZET_RE = re.compile(r"(\d+) failed|(\d+) passed|(\d+) errors?")
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")


def hata(mesaj):
    print("HATA:", mesaj)
    sys.exit(1)


def pytest_ozeti(cwd, hedef="tests"):
    """cwd içinde tests/ üzerinde pytest çalıştırır; (başarısız, geçen, hata) döner.
    Hedef açıkça verilir ki kökteki yerel/geçici klasörler toplanmasın."""
    sonuc = subprocess.run(
        [sys.executable, "-m", "pytest", hedef, "-q", "-p", "no:cacheprovider"],
        cwd=cwd, capture_output=True, text=True, env=ENV,
    )
    son = sonuc.stdout.strip().splitlines()[-1] if sonuc.stdout.strip() else ""
    sayilar = [0, 0, 0]
    for m in OZET_RE.finditer(son):
        for i in range(3):
            if m.group(i + 1):
                sayilar[i] = int(m.group(i + 1))
    return tuple(sayilar), son


def dosyalari_topla():
    """(kaynak dosya, zip yolu) listesi; klasörler açılır, hariç tutulanlar atlanır."""
    liste = []
    for kaynak, hedef in ICERIK:
        if not kaynak.exists():
            hata(f"Bulunamadı: {kaynak.relative_to(KOK)}")
        if kaynak.is_file():
            liste.append((kaynak, hedef))
            continue
        for dosya in sorted(kaynak.rglob("*")):
            ic = dosya.relative_to(kaynak).as_posix()
            if dosya.is_file() and not HARIC.search(ic):
                liste.append((dosya, f"{hedef}/{ic}"))
    return liste


def git_ile_ayni_mi():
    """sistemler/ ve conftest.py'de commit edilmemiş değişiklik var mı?"""
    sonuc = subprocess.run(["git", "status", "--porcelain", "--", *DEGISMEMELI],
                           cwd=KOK, capture_output=True, text=True)
    return sonuc.stdout.strip() == ""


def main():
    if not PDF_YOL.is_file():
        hata("rapor.pdf yok; önce python3 teslim/rapor_derle.py çalıştırın.")
    if not git_ile_ayni_mi():
        hata("sistemler/ veya conftest.py git'teki sürümden farklı; ödev bunu yasaklar.")

    beklenen, ozet_kok = pytest_ozeti(KOK)
    print("Repo kökünde pytest:", ozet_kok)

    dosyalar = dosyalari_topla()
    with zipfile.ZipFile(ZIP_YOL, "w", zipfile.ZIP_DEFLATED) as z:
        for kaynak, hedef in dosyalar:
            z.write(kaynak, hedef)
    print(f"Yazıldı: {ZIP_YOL.name} ({len(dosyalar)} dosya, {ZIP_YOL.stat().st_size // 1024} KB)")

    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(ZIP_YOL) as z:
            z.extractall(tmp)
        # Öğretim elemanı gibi: hedef vermeden düz "pytest".
        bulunan, ozet_zip = pytest_ozeti(tmp, hedef=".")
        print("Açılmış pakette pytest:", ozet_zip)
        if bulunan != beklenen:
            hata(f"Paketteki sonuç {bulunan}, repodaki {beklenen} ile aynı değil.")

        # Sistem kodu bayt bayt aynı mı?
        for kaynak, hedef in dosyalar:
            if hedef == "conftest.py" or hedef.startswith("sistemler/"):
                if (Path(tmp) / hedef).read_bytes() != kaynak.read_bytes():
                    hata(f"{hedef} kaynaktan farklı.")

        # Kişisel yol taraması (metin dosyaları)
        for dosya in Path(tmp).rglob("*"):
            if dosya.is_file() and dosya.suffix in {".py", ".txt", ".html", ".md", ".js", ".json"}:
                metin = dosya.read_text(encoding="utf-8", errors="ignore")
                # pytest çıktısındaki "rootdir:" satırı ham kanıttır, değiştirilmez; taramadan muaf.
                metin = "\n".join(s for s in metin.splitlines() if not s.startswith("rootdir:"))
                for y in YASAKLI:
                    if y in metin:
                        hata(f"{dosya.relative_to(tmp)} içinde '{y}' geçiyor.")

    print("Doğrulama tamam: paket açılıp test edildi, sistem kodu değişmemiş, kişisel yol yok.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
