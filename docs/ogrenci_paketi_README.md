# Mini Test Projesi — Öğrenci Paketi

Bu pakette 8 sistemin Python kodu bulunur. Grubunuz yalnızca kendisine atanan sistemi test eder. Gereksinimler ödev yönergesindedir; beklenen sonucu kod değil, gereksinimler belirler.

## Klasörler

```
sistemler/    Test edilecek kodlar (DEĞİŞTİRMEYİN)
tests/        Kendi testlerinizi buraya yazın
```

| No | Sistem | Dosya |
|---|---|---|
| 1 | Kargo ücreti hesaplayıcı | `sistemler/kargo.py` |
| 2 | Kütüphane gecikme cezası | `sistemler/kutuphane.py` |
| 3 | Harf notu hesaplama | `sistemler/not_hesaplama.py` |
| 4 | Sinema bileti fiyatı | `sistemler/sinema.py` |
| 5 | Şifre ve hesap kilitleme | `sistemler/hesap.py` |
| 6 | Sepet ve kupon | `sistemler/sepet.py` |
| 7 | Otopark ücreti | `sistemler/otopark.py` |
| 8 | Trafik ışığı denetleyicisi | `sistemler/trafik_isigi.py` |

## Kurulum

Python 3.10 veya üstü gerekir.

```
pip install pytest coverage
```

## Testleri çalıştırma

Paketin ana klasöründeyken:

```
pytest -v
```

## Kapsama ölçümü

İfade ve dal kapsaması için (örnek: sistem 1):

```
coverage run --branch --source=sistemler -m pytest
coverage report -m
coverage html
```

`coverage report -m` çıktısında `Missing` sütunu kapsanmayan satırları, `BrPart` sütunu kısmen kapsanan dalları gösterir. `coverage html` komutu `htmlcov/index.html` dosyasını üretir; teslim paketinizdeki `kapsama/` klasörüne bunu koyun.

Yalnızca kendi sisteminizin kapsamasını görmek için `--source=sistemler` yerine dosya adını verin, örneğin `--include=sistemler/kargo.py`.

## Test yazma

`tests/test_ornek.py` dosyasında pytest'in temel kullanımı gösterilmiştir. Kendi sisteminiz için `tests/test_<sistem>.py` adında yeni bir dosya açın. Her testin docstring'ine veya yorumuna ilgili test durumu kimliğini (TD-xx) ve gereksinimi (Gx) yazın; bu, raporunuzdaki izlenebilirlik tablosuyla eşleşmelidir.

Bir test başarısız olduğunda bunun iki nedeni olabilir: kodda hata vardır ya da beklenen sonucu yanlış yazmışsınızdır. Hata raporu yazmadan önce gereksinimi tekrar okuyun.
