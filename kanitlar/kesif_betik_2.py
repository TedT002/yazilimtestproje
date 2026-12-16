import sys
sys.path.insert(0,'sistemler')
from sepet import sepet_toplami
def dene(no, aciklama, urunler, kupon=None):
    print(f"[E-{no}] {aciklama}")
    k = urunler if len(repr(urunler))<80 else f"<{len(urunler)} satir>"
    print(f"     girdi : sepet_toplami({k!r}, {kupon!r})")
    try:
        r = sepet_toplami(urunler, kupon)
        print(f"     sonuc : {r!r}  (tip: {type(r).__name__})")
    except Exception as e:
        print(f"     sonuc : {type(e).__name__}: {e}")
print("=== K. Ek yoklamalar (ikinci tur) ===")
print("[E-K0] float birikimi: sum([0.1]*1000) =", repr(sum([0.1]*1000)), "; sum([0.1]*3000) =", repr(sum([0.1]*3000)))
dene("K1","bosluklu kupon, 250 TL (indirim uygulaniyor mu)",[(250.0,1)]," INDIRIM10 ")
dene("K2","kontrol: ayni sepet kuponsuz",[(250.0,1)],None)
dene("K3","kucuk harf 'indirim10', 250 TL",[(250.0,1)],"indirim10")
dene("K4","1000 satir x 0.1 (gercek ara toplam 100,00) + KARGOBEDAVA",[(0.1,1)]*1000,"KARGOBEDAVA")
dene("K5","kontrol: tek satir 100.0 + KARGOBEDAVA",[(100.0,1)],"KARGOBEDAVA")
dene("K6","3000 satir x 0.1 (gercek ara 300,00) + 50TL",[(0.1,1)]*3000,"50TL")
dene("K7","10 satir x 0.1 x ... 3 x 0.1 = 0.30000000000000004 esigi yok; 10 satir (0.7,1)+... ",[(0.7,1)]*10,None)
dene("K8","tamsayi fiyat 500 adet 1 (donus tipi)",[(500,1)],None)
dene("K9","tamsayi fiyat 100 adet 1 + KARGOBEDAVA (donus tipi)",[(100,1)],"KARGOBEDAVA")
dene("K10","tamsayi fiyat 10, adet 1 (donus tipi)",[(10,1)],None)
dene("K11","INDIRIM10 + 500 esigi: 300x2=600? ara 600 indirimli 540",[(600.0,1)],"INDIRIM10")
dene("K12","INDIRIM10 ara 520 (indirimli 468)",[(520.0,1)],"INDIRIM10")
dene("K13","INDIRIM10 ara 200.00 (tam esik)",[(200.0,1)],"INDIRIM10")
dene("K14","fiyat 0 + adet 0, tek urun (ara 0)",[(0,0)],None)
dene("K15","fiyat 0, KARGOBEDAVA ara 0",[(0.0,5)],"KARGOBEDAVA")
dene("K16","50TL ve inf",[(float('inf'),1),(5.0,1)],"50TL")
dene("K17","bytes kupon b'INDIRIM10' 250 TL",[(250.0,1)],b"INDIRIM10")
dene("K18","bytes kupon b'' ",[(250.0,1)],b"")
