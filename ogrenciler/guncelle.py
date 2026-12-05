from utils.kontrol import ogrenci_sec


def ogrenci_guncelle(ogrenciler):
    indeks = ogrenci_sec(ogrenciler)

    if indeks is None:
        return

    yeni_ad = input("Öğrencinin yeni adı ve soyadı: ")

    ogrenciler[indeks]["ad"] = yeni_ad

    print("Öğrenci başarıyla güncellendi.")