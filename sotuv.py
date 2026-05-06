import getpass
database = {
    "Drinks": {
        "Kola": 142, "Pepsi": 154, "Fanta": 145, "Sayhun": 214, "Smile": 124
    },
    "Vegetables": {
        "Carrot": 1548.6, "Potatoes": 2156.2, "Onion": 1254.4, "Eggplant": 125
    },
    "Cereal-products": {
        "Rice": 4587, "Wheat": 3254.4, "Peas": 968, "Mosh": 658, "Bean": 859.2, "Corn": 1454
    },
    "Fruits": {
        "Banana": 125, "Apple": 457.7, "Apelsin": 786, "Apricot": 456
    },
    "Snacks": {
        "Chips": 300, "Chocolate": 500, "Candy": 700
    },
    "Dairy-products": {
        "Milk": 2000, "Cheese": 300, "Yogurt": 500
    },
    "Bakery-products": {
        "Bread": 200, "Croissant": 150, "Bagel": 100
    },
    "Meat": {
        "Beef": 500, "Chicken": 800, "Pork": 300
    },
    "Frozen-food": {
        "Fish": 400, "Shrimp": 600, "Pizza": 200
    },
    "Condiments": {
        "Salt": 500, "Pepper": 300, "Ketchup": 400
    },
    "Cleaning-products": {
        "Soap": 200, "Detergent": 300, "Bleach": 150
    }
}
database_r_qosh = {}
database_r_sot = {} 
for key, value in database.items():
    database_r_qosh[key] = value.copy()
    for key_2, value_2 in database_r_qosh[key].items():
        database_r_qosh[key][key_2] = 0
for key, value in database.items():
    database_r_sot[key] = value.copy()
    for key_2, value_2 in database_r_sot[key].items():
        database_r_sot[key][key_2] = 0
#############################################     MAHSULOTNI KO'RISH BO'LIMI    ##################################################
print("Sotuv bo'limizda bor mahsulotlar ro'yhati".center(135))
for key, value in database.items():
    print(135*"■")
    print(key.center(135))
    print(135*"■")
    for key_2, value_2 in value.items():
        print(key_2, end="  ")
    print()
print("Hurmatli foydalanuvchi bizning online marketimizga xush kelibsiz!".center(135))
while True:
    print("1.Mahsulot qo'shish\n2.Mahsulot sotish\n3.Hisobot bo'limi\n0.Dasturni tugatish")
    menu=input("Tanlang: ")
#############################################     MAHSULOTNI QO'SHISH BO'LIMI    ##################################################
    if menu == '1':
        while True:
            mahsulot_oilasi=input("Qanday mahsulot qo'shmoqchisiz?\nAgar mahsulot qo'shmasangiz 0 ni bosing\nMahsulodingiz oilasini kiriting: ")
            if mahsulot_oilasi == '0':
                break
            else:
                if not (mahsulot_oilasi in database):
                    database[mahsulot_oilasi] = {}
                    database_r_qosh[mahsulot_oilasi] = {}
                    yangi_mahsulot_nomi = input("Mahsulotni nomini kiriting: ")
                    while True:
                        yangi_mahsulot_miqdori = input("Mahsulotni miqdorini kiritng: ")
                        if yangi_mahsulot_miqdori.isdigit () and int(yangi_mahsulot_miqdori) > 0:
                            database[mahsulot_oilasi][yangi_mahsulot_nomi] = int(yangi_mahsulot_miqdori)
                            database_r_qosh[mahsulot_oilasi][yangi_mahsulot_nomi] = int(yangi_mahsulot_miqdori)
                            break
                        else:
                            print("   Siz mahsulot miqdorini xato kiritdingiz! Iltimos qayta urinib ko'ring!   ".center(135))
                            continue
                else:
                    yangi_mahsulot_nomi = input("Mahsulotni nomini kiriting: ")
                    if yangi_mahsulot_nomi in database[mahsulot_oilasi].keys():
                        print("Bu mahsulot do'konda bor!\nSiz mahsulot miqdorini kiritasizmi?".center(135))
                        ha_yoki_yoq=input("Ha✅/Yo'q❎: ")
                        if ha_yoki_yoq=='Ha':
                            while True:
                                yangi_mahsulot_miqdori = input("Mahsulotni miqdorini kiritng: ")
                                if yangi_mahsulot_miqdori.isdigit () and int(yangi_mahsulot_miqdori) > 0:
                                    database[mahsulot_oilasi][yangi_mahsulot_nomi] += int(yangi_mahsulot_miqdori)
                                    database_r_qosh[mahsulot_oilasi][yangi_mahsulot_nomi] = int(yangi_mahsulot_miqdori)  
                                    break
                                else:
                                    print("   Siz mahsulot miqdorini xato kiritdingiz! Iltimos qayta urinib ko'ring!   ".center(135))
                                    continue
                        else:
                            print("Mahsulot o‘zgartirilmadi!".center(135))
                    else:
                        while True:
                                yangi_mahsulot_miqdori = input("Mahsulotni miqdorini kiritng: ")
                                if yangi_mahsulot_miqdori.isdigit () and int(yangi_mahsulot_miqdori) > 0:
                                    database[mahsulot_oilasi][yangi_mahsulot_nomi] = int(yangi_mahsulot_miqdori)
                                    database_r_qosh[mahsulot_oilasi][yangi_mahsulot_nomi] = int(yangi_mahsulot_miqdori)
                                    break
                                else:
                                    print("   Siz mahsulot miqdorini xato kiritdingiz! Iltimos qayta urinib ko'ring!   ".center(135))
                                    continue
                print("   Mahsulot qo'shildi!   ".center(135, '■'))
#############################################     MAHSULOTNI SOTISH BO'LIMI      ##################################################
    elif menu == '2':
        while True:
            mahsulot_oilasi=input("Qanday mahsulot sotmoqchisiz?\nAgar mahsulot sotmasangiz 0 ni bosing\nMahsulodingiz oilasini kiriting: ")
            if mahsulot_oilasi == '0':
                break
            else:
                if not (mahsulot_oilasi in database):
                    print("Bunday mahsulot oialasi yo'q!".center(135))
                    continue
                else:
                    mahsulot_nomi=input("Mahsulot nomini kiriting: ")
                    if mahsulot_nomi in database[mahsulot_oilasi].keys():
                        while True:
                            mahsulot_miqdori=input('Miqdorini kiriting: ')
                            if mahsulot_miqdori.isdigit () and int(mahsulot_miqdori) > 0:
                                if database[mahsulot_oilasi][mahsulot_nomi] >= int(mahsulot_miqdori):
                                    database[mahsulot_oilasi][mahsulot_nomi] -= int(mahsulot_miqdori)
                                    database_r_sot[mahsulot_oilasi][mahsulot_nomi] = int(mahsulot_miqdori)
                                    print("   Mahsulot sotildi!   ".center(135, "■"))
                                    if database[mahsulot_oilasi][mahsulot_nomi] == 0:
                                        del database[mahsulot_oilasi][mahsulot_nomi]
                                    break
                                else:
                                    print("Mahsulot miqdori yetarli emas!".center(135))
                                    continue
                            else:
                                print("Mahsulot miqdori noto'g'ri kiritildi!".center(135))
                                continue
                    else:
                        print("Bunday mahsulot yo'q!".center(135))
#############################################     HISOBOTNI KO'RISH BO'LIMI      ##################################################
    elif menu == '3':
        while True:
            print("Admin bo'limiga kirishni davom etasizmi?".center(135))
            ha_yoki_yoq=input("Ha✅/Yo'q❎: ")
            if ha_yoki_yoq=='Ha':
                login = input("🤵Loginni kiriting: ")
                password = getpass.getpass("🔒Passwordni kiriting: ")
                if login == "Alibek" and password == "Alibek09122006":
                    print("   Admin bo'limi🤵   ".center(135))
                    while True:
                        print("1.Qo'shilgan mahsulotlar\n2.Sotilgan mahsulotlar\n3.Database ko'rish\nAdmin bo'limdan chiqish uchun 0 ni bosing😊")
                        ad_menu=input("Tanlang: ")
                        if ad_menu == '1':
                            print(database_r_qosh)
                            # break
                        elif ad_menu == '2':
                            print(database_r_sot)
                            # break
                        elif ad_menu == '3':
                            print(database)
                            # break
                        elif ad_menu == '0':
                            break
                        print("   Admin bo'limi🤵   ".center(135))

                else:
                    print("   Qaytadan urinib ko'ring login yoki parol xato!   ".center(135))
                    continue
            else:
                print("   Admin bo'limidan chiqildi!   ".center(135))
                break
#############################################     DASTURNI TUGATISH BO'LIMI      ##################################################
    elif menu == '0':
        print("Hurmatli foydalanuvchi bizning online marketimizga foydalanganiz uchun mamnunmiz😁".center(135))
        break
    else:
        print("   Noto'g'ri amal!   ".center(135, '■'))
        continue
############################################            DASTUR TUGADI            ##################################################

print ("jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")