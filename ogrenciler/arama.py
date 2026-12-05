def ogrenci_ara(ogrenciler):
    aranan = input("Aramak istediğiniz öğrenci: ").lower()

    bulundu = False

    for ogrenci in ogrenciler:
        if aranan in ogrenci["ad"].lower():
            print("Öğrenci:", ogrenci["ad"])
            bulundu = True

    if bulundu == False:
        print("Aranan öğrenci bulunamadı.")