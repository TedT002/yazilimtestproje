# 3. Beyaz kutu testleri ve kapsama

> Issue: #8, #9 · Sorumlu: beyaz kutu ve otomasyon

## 3.1 pytest testleri
`tests/test_sepet.py` — bileşen 2 test durumlarının kodlanmış hali.

## 3.2 Kapsama ölçümü
```
coverage run --branch --include=sistemler/sepet.py -m pytest
coverage report -m
coverage html -d kapsama/htmlcov
```
| Ölçüm | İlk çalıştırma | Ek testlerden sonra |
|---|---|---|
| İfade kapsaması | | |
| Dal kapsaması | | |

## 3.3 Kapsanmayan dallar için eklenen testler
| Dal (satır) | Eklenen test | Gerekçe |
|---|---|---|

## 3.4 Yorum: %100 dal kapsaması tüm hataları bulduğumuz anlamına gelir mi?
