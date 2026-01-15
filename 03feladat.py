#3. feladat – Iteráció (for loop) + lista kezelése
#Feladat: Kérj be egy egész számot n, majd generálj egy listát az 1-től n-ig terjedő számokból. Írd ki,
#mely számok oszthatók 3-mal, és add össze ezeket.

n = int(input("Adj meg egy egész számot: "))

szamok = list(range(1, n + 1))
osszeg = 0
harommal_oszthato=[]

print("3-mal osztható számok:")

for szam in szamok:
    if szam % 3 == 0:
        harommal_oszthato.append(szam)
        osszeg += szam

print(f"A 3-mal osztható számok: {harommal_oszthato}")
print(f"A 3-mal osztható számok összege: {osszeg}")
