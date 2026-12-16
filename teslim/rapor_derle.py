#!/usr/bin/env python3
"""Rapor derleyici: 7 bileşeni birleştirip rapor.md, rapor.html ve (mümkünse) rapor.pdf üretir.

Kullanım (proje kökünden veya herhangi bir yerden):
    python3 teslim/rapor_derle.py

Neden böyle: Bileşen dokümanları ayrı .md dosyalarıdır ve birbirine
"01_test_esasi.md#12-..." gibi göreli bağlantılarla bakar. Tek dosyada bu
bağlantılar kırılacağı için her başlığa bileşen önekli bir çapa (b01-..., b02-...)
verilir ve bağlantılar bu çapalara çevrilir.

Bağımlılık: python-markdown (tables, fenced_code, attr_list). PDF için sistemde
bir Chromium/Chrome bulunursa --headless --print-to-pdf kullanılır; yoksa
rapor.html üretilir ve tarayıcıdan "Yazdır -> PDF olarak kaydet" yapılır.
"""
import datetime
import glob
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

# ---------------------------------------------------------------------------
# YAPILANDIRMA (taşıma sonrası yalnızca bu blok değiştirilir)
# ---------------------------------------------------------------------------
BURASI = Path(__file__).resolve().parent      # çıktıların yazıldığı klasör (teslim/)
KOK = BURASI.parent                           # proje kökü (teslim/ -> kök)

# (bileşen no, aday kaynak yolları - köke göre). İlk bulunan kullanılır.
KAYNAKLAR = [
    ("01", ["docs/01_test_esasi.md"]),
    ("02", ["docs/02_kara_kutu.md"]),
    ("03", ["docs/03_beyaz_kutu.md"]),
    ("04", ["docs/04_kesif_testi.md"]),
    ("05", ["docs/05_kullanici_hikayesi.md"]),
    ("06", ["docs/06_risk_analizi.md"]),
    ("07", ["docs/07_hata_raporlari.md"]),
]

# Kapakta gösterilecek ekip: (GitHub, rol, ad soyad). Ad soyadlar teslim_bildirimi.md ile
# aynıdır; eksik soyadlar teslimden önce burada tamamlanıp betik yeniden çalıştırılır.
UYELER = [
    ("@TedT002", "Kara kutu sorumlusu", "TedT"),
    ("@elanur-kilic", "Beyaz kutu ve otomasyon sorumlusu", "Elanur Kılıç"),
    ("@lilahoshi", "Test yöneticisi", "Leyla"),
]


PDF_ADI = "rapor.pdf"
YASAKLI = ["/home/"]   # teslim çıktılarında kişisel mutlak yol geçmemeli
# ---------------------------------------------------------------------------

CSS = """
@page { size: A4; margin: 18mm 15mm 18mm 15mm; }
body { font-family: 'DejaVu Sans', 'Liberation Sans', Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1a1a1a; max-width: 190mm; margin: 0 auto; }
h1 { font-size: 18pt; border-bottom: 2px solid #333; padding-bottom: 4px; margin-top: 0; page-break-before: always; }
#b07-72-değerlendirme { page-break-before: always; }
h1.kapak-baslik { page-break-before: avoid; border: none; font-size: 24pt; }
h2 { font-size: 14pt; margin-top: 20px; border-bottom: 1px solid #bbb; }
h3 { font-size: 11.5pt; margin-top: 16px; }
h4 { font-size: 10.5pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px 0; font-size: 8.5pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #999; padding: 3px 5px; vertical-align: top; overflow-wrap: break-word; }
th { background: #eee; }
code { font-family: 'DejaVu Sans Mono', 'Liberation Mono', monospace; font-size: 8.5pt; background: #f3f3f3; padding: 0 2px; overflow-wrap: break-word; }
pre { background: #f3f3f3; padding: 6px; font-size: 8pt; white-space: pre-wrap; overflow-wrap: break-word; page-break-inside: avoid; }
pre code { background: none; padding: 0; }
blockquote { margin: 6px 0; padding-left: 10px; border-left: 3px solid #bbb; color: #444; }
a { color: #0b4f9c; text-decoration: none; }
.kapak { text-align: center; margin-top: 60mm; }
.kapak .alt { font-size: 14pt; margin: 6px 0; }
.kapak table { width: auto; margin: 24px auto; font-size: 11pt; }
.icindekiler h1 { page-break-before: always; }
.icindekiler ul { list-style: none; padding-left: 0; }
.icindekiler ul ul { padding-left: 18px; }
.icindekiler li { margin: 2px 0; }
"""


def kaynak_bul(adaylar):
    for a in adaylar:
        p = KOK / a
        if p.is_file():
            return p
    raise FileNotFoundError("Kaynak bulunamadı: " + " | ".join(adaylar))


def gh_slug(metin):
    """GitHub tarzı çapa: küçük harf, noktalama silinir, boşluk -> '-'.
    Türkçe karakterler korunur; böylece kaynaklardaki '#12-...varsayımlar'
    bağlantıları aynen eşleşir."""
    t = metin.strip().lower()
    t = re.sub(r"`", "", t)
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    return re.sub(r"\s", "-", t)


def bilesen_isle(no, metin):
    """Bir bileşeni işler: başlıklara çapa ekler, belgeler arası bağlantıları çevirir.
    Dönen: (işlenmiş metin, [(seviye, başlık, çapa)])"""
    satirlar = metin.split("\n")
    cikti, basliklar, kullanilan = [], [], {}
    kod_blogu = False
    for s in satirlar:
        if s.lstrip().startswith("```"):
            kod_blogu = not kod_blogu
        m = None if kod_blogu else re.match(r"^(#{1,4})\s+(.*?)\s*$", s)
        if m:
            seviye = len(m.group(1))
            baslik = m.group(2)
            slug = gh_slug(baslik)
            n = kullanilan.get(slug, 0)
            kullanilan[slug] = n + 1
            ek = f"-{n}" if n else ""
            capa = f"b{no}-{slug}{ek}"
            if seviye == 1:
                capa = f"b{no}"
            basliklar.append((seviye, baslik, capa))
            s = f"{m.group(1)} {baslik} {{#{capa}}}"
        cikti.append(s)
    metin = "\n".join(cikti)

    # Belgeler arası bağlantılar: 01_test_esasi.md#12-... -> #b01-12-...
    def bag(m):
        hedef_no, frag = m.group(1), m.group(2)
        if frag:
            return f"](#b{hedef_no}-{frag[1:]})"
        return f"](#b{hedef_no})"

    metin = re.sub(r"\]\((\d\d)_[a-z_]+\.md(#[^)]*)?\)", bag, metin)
    # Aynı belge içi bağlantılar: (#frag) -> (#bNN-frag)
    metin = re.sub(r"\]\(#(?!b\d\d)([^)]*)\)", lambda m: f"](#b{no}-{m.group(1)})", metin)
    return metin, basliklar


def tarayici_bul():
    for ad in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"):
        yol = shutil.which(ad)
        if yol:
            return yol
    # Playwright önbelleğindeki Chromium (varsa)
    adaylar = glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome"))
    adaylar += glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux*/chrome-headless-shell"))
    return adaylar[0] if adaylar else None


def main():
    bugun = datetime.date.today().isoformat()
    parcalar, tum_basliklar = [], []
    kaynak_yollari = []
    for no, adaylar in KAYNAKLAR:
        yol = kaynak_bul(adaylar)
        kaynak_yollari.append(yol)
        metin = yol.read_text(encoding="utf-8")
        isl, bas = bilesen_isle(no, metin)
        parcalar.append(isl.strip() + "\n")
        tum_basliklar.append((no, bas, yol.relative_to(KOK)))
        print(f"  bileşen {no}: {yol.relative_to(KOK)} ({len(bas)} başlık)")

    # Kapak ve içindekiler (HTML bloğu olarak; rapor.md'de de aynen durur)
    uye_satirlari = "".join(
        f"<tr><td>{html.escape(k)}</td><td>{html.escape(r)}</td><td>{html.escape(a)}</td></tr>" for k, r, a in UYELER
    )
    kapak = (
        '<div class="kapak">\n'
        '<h1 class="kapak-baslik">Yazılım Testi Dönem Ödevi</h1>\n'
        '<p class="alt">Grup F · Sistem 6: Sepet ve Kupon (sepet.py)</p>\n'
        '<p class="alt">Test raporu</p>\n'
        '<table><tr><th>GitHub</th><th>Rol</th><th>Ad soyad</th></tr>'
        + uye_satirlari + "</table>\n"
        f'<p class="alt">{bugun}</p>\n</div>\n'
    )
    ic = ["<div class=\"icindekiler\">", "<h1 style=\"page-break-before: always\">İçindekiler</h1>", "<ul>"]
    for no, bas, _ in tum_basliklar:
        ic.append("<li>")
        ilk = True
        alt_acik = False
        for seviye, baslik, capa in bas:
            if seviye == 1:
                ic.append(f'<a href="#{capa}">{html.escape(baslik)}</a>')
            elif seviye == 2:
                if not alt_acik:
                    ic.append("<ul>")
                    alt_acik = True
                ic.append(f'<li><a href="#{capa}">{html.escape(baslik)}</a></li>')
        if alt_acik:
            ic.append("</ul>")
        ic.append("</li>")
    ic += ["</ul>", "</div>"]
    icindekiler = "\n".join(ic) + "\n"

    govde = kapak + "\n" + icindekiler + "\n" + "\n\n".join(parcalar)
    md_yol = BURASI / "rapor.md"
    md_yol.write_text(govde, encoding="utf-8")

    html_govde = markdown.markdown(
        govde, extensions=["tables", "fenced_code", "attr_list", "md_in_html"], output_format="html5"
    )
    # İçindekiler ve kapak HTML blokları md_in_html ile işlenmiş olabilir; sorun değil.
    tam = (
        "<!doctype html>\n<html lang=\"tr\"><head><meta charset=\"utf-8\">"
        "<title>Grup F Sistem 6 Test Raporu</title>"
        f"<style>{CSS}</style></head><body>\n{html_govde}\n</body></html>\n"
    )
    html_yol = BURASI / "rapor.html"
    html_yol.write_text(tam, encoding="utf-8")
    print("Yazıldı:", md_yol.name, html_yol.name)

    # Kırık çapa kontrolü
    idler = set(re.findall(r'id="([^"]+)"', tam))
    kirik = sorted({h for h in re.findall(r'href="#([^"]+)"', tam) if h not in idler})
    print("Kırık iç bağlantı sayısı:", len(kirik), kirik[:10])
    if kirik:
        print("HATA: kırık iç bağlantılar var, derleme başarısız sayıldı.")
        return 1

    bulunan = yasakli_kontrol(md_yol, html_yol, BURASI / PDF_ADI)
    if bulunan:
        print("HATA: yasaklı ifade bulundu:", bulunan)
        return 1

    tarayici = tarayici_bul()
    pdf_yol = BURASI / PDF_ADI
    eski_pdf_uyarisi(pdf_yol, kaynak_yollari)
    if tarayici:
        komut = [tarayici, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                 f"--print-to-pdf={pdf_yol}", html_yol.as_uri()]
        sonuc = subprocess.run(komut, capture_output=True, text=True, timeout=180)
        if pdf_yol.is_file() and pdf_yol.stat().st_size > 0:
            print("PDF üretildi:", pdf_yol.name, f"({pdf_yol.stat().st_size // 1024} KB), tarayıcı: {tarayici}")
            bulunan = yasakli_kontrol(md_yol, html_yol, pdf_yol)
            if bulunan:
                print("HATA: PDF metninde yasaklı ifade bulundu:", bulunan)
                return 1
        else:
            print("PDF üretilemedi:", sonuc.stderr[-300:])
            talimat()
            return 1
    else:
        print("Chromium/Chrome bulunamadı; rapor.html üretildi, PDF elle alınmalı.")
        talimat()
    return 0


def yasakli_kontrol(md_yol, html_yol, pdf_yol):
    """rapor.md, rapor.html ve (varsa) PDF metninde çalışma klasörü adları ve kişisel yollar geçmemeli."""
    bulunan = []
    for p in (md_yol, html_yol):
        metin = p.read_text(encoding="utf-8")
        bulunan += [f"{p.name}: '{y}'" for y in YASAKLI if y in metin]
    if pdf_yol.is_file() and shutil.which("pdftotext"):
        metin = subprocess.run(["pdftotext", str(pdf_yol), "-"], capture_output=True, text=True).stdout
        bulunan += [f"{pdf_yol.name} (metin): '{y}'" for y in YASAKLI if y in metin]
    return bulunan


def eski_pdf_uyarisi(pdf_yol, kaynak_yollari):
    """Mevcut PDF kaynak .md dosyalarından eskiyse uyarır (yeniden üretilecek / elle alınacak)."""
    if pdf_yol.is_file():
        en_yeni = max(p.stat().st_mtime for p in kaynak_yollari)
        if pdf_yol.stat().st_mtime < en_yeni:
            print(f"UYARI: {pdf_yol.name} kaynak .md dosyalarından eski; güncel değil.")


def talimat():
    print(
        "PDF için: rapor.html dosyasını bir tarayıcıda açın, Yazdır (Ctrl+P) -> "
        "Hedef: PDF olarak kaydet -> A4, kenar boşluğu varsayılan, 'Arka plan grafikleri' açık; "
        "dosya adı rapor.pdf olsun ve teslim/ altına kaydedin."
    )


if __name__ == "__main__":
    sys.exit(main())
