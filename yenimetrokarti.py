password = 2007
c = 0
emeliyyatlar = []
keçid_sayi = 0
borc = 0
balans = 0.2

while c < 3:
    q = int(input("PIN-i daxil edin: "))
    if q == password:
        print("PIN düzgün daxil edildi. Xoş gəlmisiniz!")
        break
    else:
        c += 1
        print("PIN səhvdir.")
        if c == 3:
            print("Kartınız bloklanmışdır.")
            exit()


while True:
    print("1 - Balansa bax")
    print("2 - Balansı artır")
    print("3 - Gediş")
    print("4 - Son əməliyyatlar")
    print("5 - Endirim haqqqinda məlumat")
    print("6 - Çıxış")

    f = int(input("Birini seçin: "))

    if f == 1:
        print("Balansınız:", balans, "AZN")

    elif f == 2:
        p = int(input("Məbləği daxil edin (1-100): "))
        if 1 <= p <= 100:
            balans += p
            emeliyyatlar.append(f"{p} AZN daxil edildi")

            if borc > 0:
                odeme = min(borc, balans)
                borc -= odeme
                balans -= odeme
                emeliyyatlar.append(f"{odeme} AZN borc ödəndi")

            print("Balansınız:", balans)
        else:
            print("Gündəlik limit aşılmış və ya yanlış məbləğ daxil edilmis.")

    elif f == 3:
        keçid_haqqi = 0.4
        if keçid_sayi >= 2:
            keçid_haqqi = 0.36
        if keçid_sayi >= 5:
            keçid_haqqi = 0.3

        if balans >= keçid_haqqi:
            balans -= keçid_haqqi
            keçid_sayi += 1
            emeliyyatlar.append(f"{keçid_haqqi} AZN keçid haqqı çıxıldı")
            print("Turnerdən keçid uğurlu oldu!")
        else:
            secim = int(input("Balans kifayət etmir. Borc almaq istəyirsiniz? (1 - Hə, 2 - Yox): "))
            if secim == 1:
                balans += 0.4
                borc += 0.4
                emeliyyatlar.append("0.4 AZN borc alındı")
                print("Borc uğurla əlavə olundu.")
            else:
                print("Zəhmət olmasa balansi artırın.")

    elif f == 4:
        if emeliyyatlar:
            N = int(input("Neçə son əməliyyatı görmək istəyirsiniz? "))
            if N > len(emeliyyatlar):
                N = len(emeliyyatlar)
            print("Son əməliyyatlar:")
            print(emeliyyatlar[-N:])
        else:
            print("Əməliyyat tapılmadı.")
    elif f == 5:
        print("Azərbaycan daxilinde metro/avtobus gedis haqlarina endirim olunmadigi ucun, tessufki endirimden istifade ede bilmek mümmkün deyil(Kodlasdira bilmedim")
    elif f == 6:
        print("Çıxış edildi.")
        break

    else:
        print("Yanlış seçim.")

