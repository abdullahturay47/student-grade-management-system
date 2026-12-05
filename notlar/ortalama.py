from utils.kontrol import ogrenci_sec


def not_ortalama(ogrenciler):
    indeks = ogrenci_sec(ogrenciler)

    if indeks is None:
        return

    ogrenci = ogrenciler[indeks]
    notlar = ogrenci["notlar"]

    if len(notlar) == 0:
        print("Öğrencinin kayıtlı notu bulunmamaktadır.")
        return

    ortalama = sum(notlar) / len(notlar)

    if ortalama >= 85:
        durum = "Pekiyi"
    elif ortalama >= 70:
        durum = "İyi"
    elif ortalama >= 60:
        durum = "Orta"
    elif ortalama >= 50:
        durum = "Geçer"
    else:
        durum = "Başarısız"

    print("Öğrenci:", ogrenci["ad"])
    print("Notları:", notlar)
    print("Not ortalaması:", round(ortalama, 2))
    print("Başarı durumu:", durum)