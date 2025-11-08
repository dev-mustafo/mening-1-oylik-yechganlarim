
# # 2-misol

# yosh = int(input("Yoshingiz nechida? "))

# if yosh <= 4:

#     print("Kirish bepul")

# elif 4< yosh <=12:

#     print("Kirish narxi 5000 so'm")
 
# else:
#     print("Kirish narxi 10000 so'm")



# # 3-misol
# son1 = int(input("Birinchi sonni kiriting: "))
# son2 = int(input("Ikkinchi sonni kiriting: "))
# if son1 > son2:
#     print(f"{son1} katta son")
# elif son2 > son1:
#     print(f"{son2} katta son")
# else:
#     print("Sonlar teng")
   

# # 4-misol
# mahsulotlar = ['non', 'un', 'yog\'', 'tuxum', 'shakar', 'choy', 'qahva', 'sut', 'piyoz', 'kartoshka']
# savat = []
# for n in range(5):
#     savat.append(input(f"Savatga {n+1}-mahsulotni kiriting: "))
# for mahsulot in savat:
#     if mahsulot in mahsulotlar:
#         print(f"{mahsulot} do'konimizda bor")
#     else:
#         print(f"{mahsulot} do'konimizda yo'q")






menu = ['osh','qazonkabob','shashlik','norin','somsa','manti','lag\'mon','chuchvara']
buyurtmalar = ['osh','somsa','manti','beshbarmak']
print("Menyudagi taomlar:")
print(menu)
print("\nBuyurtmalar:")
print(buyurtmalar)
for taom in buyurtmalar:
    if taom in menu:
        print(f"Menuda {taom} bor")
    else:
        print(f"Kechirasiz, menuda {taom} yo'q")  
if ovqat maqulmi:
    print("Buyurtmangiz qabul qilindi")
    print("tolov naht puldami yoki kartami?")
else:
    print("Buyurtmangiz qabul qilinmadi")