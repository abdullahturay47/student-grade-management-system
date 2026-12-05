from utils.kontrol import ogrenci_sec


def ogrenci_sil(ogrenciler):
    indeks = ogrenci_sec(ogrenciler)

    if indeks is None:
        return

    ogrenciler.pop(indeks)
    print("Öğrenci başarıyla silindi.")