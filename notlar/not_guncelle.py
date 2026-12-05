from utils.kontrol import ogrenci_sec, sayi_al


def not_guncelle(ogrenciler):
    indeks = ogrenci_sec(ogrenciler)

    if indeks is None:
        return

    notlar = ogrenciler[indeks]["notlar"]

    if len(notlar) == 0:
        print("Öğrencinin kayıtlı notu bulunmamaktadır.")
        return

    sayac = 1

    for not_degeri in notlar:
        print(sayac, "-", not_degeri)
        sayac += 1

    not_secim = sayi_al("Güncellenecek notun numarası: ")

    if not_secim >= 1 and not_secim <= len(notlar):
        yeni_not = sayi_al("Yeni notu giriniz: ")

        if yeni_not >= 0 and yeni_not <= 100:
            notlar[not_secim - 1] = yeni_not
            print("Not başarıyla güncellendi.")
        else:
            print("Not 0 ile 100 arasında olmalıdır!")
    else:
        print("Geçersiz not numarası!")