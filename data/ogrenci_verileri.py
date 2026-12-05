import json

def ogrencileri_yukle():
    with open("data/ogrenciler.json", "r", encoding="utf-8") as dosya:
        ogrenciler = json.load(dosya)

    return ogrenciler

def ogrencileri_kaydet(ogrenciler):
    with open("data/ogrenciler.json", "w", encoding="utf-8") as dosya:
        json.dump(ogrenciler, dosya, ensure_ascii=False, indent=4)