#2. feladat – Szelekció + logikai operátorok
#Feladat: Kérj be három számot, majd írd ki, hogy mindhárom páros, mindhárom páratlan, vagy
#kevert.

a = int(input("Add meg az első számot: "))
b = int(input("Add meg a második számot: "))
c = int(input("Add meg a harmadik számot: "))

if a % 2 == 0 and b % 2 == 0 and c % 2 == 0:
    print("Mindhárom megadott szám páros.")
elif a % 2 != 0 and b % 2 != 0 and c % 2 != 0:
    print("Mindhárom megadott szám páratlan.")
else:
    print("A megadott számok keverten párosak és páratlanok.")