def sinif_ortalama(ogrenciler):
    toplam = 0
    sayac = 0

    for ogrenci in ogrenciler:
        notlar = ogrenci["notlar"]

        if len(notlar) > 0:
            ortalama = sum(notlar) / len(notlar)

            toplam += ortalama
            sayac += 1

    if sayac == 0:
        print("Hesaplanacak öğrenci notu bulunmamaktadır.")
        return

    sinif_ort = toplam / sayac

    print("Hesaplamaya katılan öğrenci sayısı:", sayac)
    print("Sınıf ortalaması:", round(sinif_ort, 2))