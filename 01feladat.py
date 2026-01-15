#1. feladat – Szelekció (if-elif-else)
#Feladat: Írj egy programot, ami bekér egy egész számot, majd kiírja, hogy pozitív páros, pozitív
#páratlan, negatív páros, negatív páratlan, vagy nulla.

szam = int(input("Adj meg egy egész számot: "))

if szam == 0:
    print("A megadaott szám a nulla.")
elif szam > 0:
    if szam % 2 == 0:
        print("A megadott szám pozitív páros szám.")
    else:
        print("A megadott szám pozitív páratlan szám.")
else:
    if szam % 2 == 0:
        print("A megadott szám negatív páros szám.")
    else:
        print("A megadott szám negatív páratlan szám.")