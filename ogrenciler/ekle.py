from data.ogrenci_verileri import ogrencileri_kaydet

def ogrenci_ekle(ogrenciler):
    print("Öğrenci ekleme bölümüne hoş geldiniz.")

    ad = input("Adınız: ")
    soyad = input("Soyadınız: ")

    notlar = []

    ogrenci = {
        "ad": ad + " " + soyad,
        "notlar": notlar
    }

    ogrenciler.append(ogrenci)
    ogrencileri_kaydet(ogrenciler)

    print("Öğrenci başarıyla eklendi.")