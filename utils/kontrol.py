from ogrenciler.listele import ogrenci_listele


def sayi_al(mesaj):
    while True:
        try:
            sayi = int(input(mesaj))
            return sayi

        except ValueError:
            print("Lütfen geçerli bir sayı giriniz!")


def ogrenci_sec(ogrenciler):
    if len(ogrenciler) == 0:
        print("Kayıtlı öğrenci bulunmamaktadır.")
        return None

    ogrenci_listele(ogrenciler)

    secim = sayi_al("Öğrenci numarasını giriniz: ")

    if secim >= 1 and secim <= len(ogrenciler):
        return secim - 1

    else:
        print("Geçersiz öğrenci numarası!")
        return None