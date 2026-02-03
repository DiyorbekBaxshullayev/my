Parol = ""

for i in range(3):

    Parol = input("Parolni kiriting : ")
    if Parol != "1234":
        print("Noto'g'ri parol")
    else:
        break

if Parol != "1234":
    print ("Parol noto'g'ri")
else:
    print("Kirish muvaffaqiyatli")