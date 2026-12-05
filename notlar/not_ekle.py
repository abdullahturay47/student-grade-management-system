from utils.kontrol import ogrenci_sec, sayi_al


def not_ekle(ogrenciler):
    indeks = ogrenci_sec(ogrenciler)

    if indeks is None:
        return

    not_degeri = sayi_al("Öğrencinin notunu giriniz: ")

    if not_degeri >= 0 and not_degeri <= 100:
        ogrenciler[indeks]["notlar"].append(not_degeri)
        print("Not başarıyla eklendi.")
    else:
        print("Not 0 ile 100 arasında olmalıdır!")