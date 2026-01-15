#4. feladat – Iteráció + feltételes logika + string kezelés
#Feladat: Kérj be egy mondatot, majd számold meg a magánhangzók számát és listázd ki, hogy
#melyik magánhangzó hányszor fordul elő.

mondat = input("Adj meg egy mondatot: ").lower()

maganhangzok = "aáeéiíoóöőuúüű"
darabok = {}
ossz_db = 0

for betu in mondat:
    if betu in maganhangzok:
        ossz_db += 1
        if betu in darabok:
            darabok[betu] += 1
        else:
            darabok[betu] = 1

print("Magánhangzók összesen:", ossz_db)
print("Előfordulások:")
for betu, db in darabok.items():
    print(f"{betu}: {db}")