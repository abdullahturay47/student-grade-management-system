from ogrenciler.ekle import ogrenci_ekle
from ogrenciler.sil import ogrenci_sil
from ogrenciler.guncelle import ogrenci_guncelle
from ogrenciler.arama import ogrenci_ara
from data.ogrenci_verileri import ogrencileri_kaydet


def ogrenci_islemleri(ogrenciler):
    secim = ""

    while secim != "5":
        print("\nÖĞRENCİ İŞLEMLERİ")
        print("1- Öğrenci Ekle")
        print("2- Öğrenci Sil")
        print("3- Öğrenci Güncelle")
        print("4- Öğrenci Ara")
        print("5- Ana Menüye Dön")

        secim = input("Seçiminiz: ")

        if secim == "1":
            ogrenci_ekle(ogrenciler)
            ogrencileri_kaydet(ogrenciler)

        elif secim == "2":
            ogrenci_sil(ogrenciler)
            ogrencileri_kaydet(ogrenciler)

        elif secim == "3":
            ogrenci_guncelle(ogrenciler)
            ogrencileri_kaydet(ogrenciler)

        elif secim == "4":
            ogrenci_ara(ogrenciler)

        elif secim == "5":
            print("Ana menüye dönülüyor.")

        else:
            print("Geçersiz seçim!")