from notlar.not_ekle import not_ekle
from notlar.not_sil import not_sil
from data.ogrenci_verileri import ogrencileri_kaydet
from notlar.not_guncelle import not_guncelle


def not_islemleri(ogrenciler):
    secim = ""

    while secim != "4":
        print("\nNOT İŞLEMLERİ")
        print("1- Not Ekle")
        print("2- Not Sil")
        print("3- Not Güncelle")
        print("4- Ana Menüye Dön")

        secim = input("Seçiminiz: ")

        if secim == "1":
            not_ekle(ogrenciler)
            ogrencileri_kaydet(ogrenciler)

        elif secim == "2":
            not_sil(ogrenciler)
            ogrencileri_kaydet(ogrenciler)

        elif secim == "3":
              not_guncelle(ogrenciler)
              ogrencileri_kaydet(ogrenciler)

        elif secim == "4":
            print("Ana menüye dönülüyor.")

        else:
            print("Geçersiz seçim!")