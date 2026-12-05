
from ogrenciler.ekle import ogrenci_ekle
from data.ogrenci_verileri import ogrencileri_yukle
from ogrenciler.listele import ogrenci_listele
from ogrenciler.isimler import ogrenci_islemleri
from notlar.isimler import not_islemleri
from notlar.ortalama import not_ortalama

uygulamaAdi = '      ÖĞRENCİ NOT SİSTEMİNE'
kullancimsj = '         Hoş Geldiniz'
kullancimsj1 = 'Hangi İşlemi Yapmak İstersiniz?'

ogrenciler = ogrencileri_yukle()

secim = ""

while secim != "5":

    print(uygulamaAdi)
    print(kullancimsj)
    print(kullancimsj1)

    Ogrenciİşlemleri = '1- Öğrenci İşlemleri'
    Notİşlemi = '2- Not İşlemleri'
    NotOrtalamasi = '3- Not Ortalaması'
    OgrenciListesi = '4- Öğrenci Listesi'
    Cikis = '5- Çıkış'

    print(Ogrenciİşlemleri)
    print(Notİşlemi)
    print(NotOrtalamasi)
    print(OgrenciListesi)
    print(Cikis)

    secim = input("Seçiminiz: ")

    print("Seçiminiz:", secim)

    if secim == "1":
     ogrenci_islemleri(ogrenciler)

    elif secim == "2":
        not_islemleri(ogrenciler)

    elif secim == "3":
        not_ortalama(ogrenciler)
        
    elif secim == "4":
         print("Öğrenci Listesi")
         ogrenci_listele(ogrenciler)
        
    elif secim == "5":
        print("Çıkış")

    else:
        print("Geçersiz seçim yaptınız!")
