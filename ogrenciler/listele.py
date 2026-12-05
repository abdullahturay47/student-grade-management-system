def ogrenci_listele (ogrenciler):
    if len(ogrenciler) == 0 :
        print("kayıtlı öğrenci bulunmamaktadır")
    else :
        sayac = 1
        for ogrenci in ogrenciler :
            print(sayac, "-", ogrenci["ad"])
    
            sayac +=1