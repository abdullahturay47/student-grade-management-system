from utils.kontrol import ogrenci_sec, sayi_al


def not_sil(ogrenciler):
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

    not_secim = sayi_al("Silinecek notun numarası: ")

    if not_secim >= 1 and not_secim <= len(notlar):
        notlar.pop(not_secim - 1)
        print("Not başarıyla silindi.")
    else:
        print("Geçersiz not numarası!")