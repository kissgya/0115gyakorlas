#5. feladat – OOP alapok (kicsit összetettebb)
#Feladat: Hozz létre egy Diak osztályt a következőkkel: - Attribútumok:
#nev (string), eletkor (int), jegyek (lista int) - Metódusok:
#- atlag() – visszaadja a jegyek átlagát
#- bemutatkozas() – kiírja: &quot;Szia, [név] vagyok, [életkor] éves.&quot;
#- szinten() – visszaadja, hogy a diák Jó, Közepes vagy Gyenge a jegyek átlaga alapján.

class Diak:
    def __init__(self, nev, eletkor, jegyek):
        self.nev = nev
        self.eletkor = eletkor
        self.jegyek = jegyek

    def atlag(self):
        if len(self.jegyek) == 0:
            return 0
        return sum(self.jegyek) / len(self.jegyek)

    def bemutatkozas(self):
        print(f"Szia, {self.nev} vagyok, {self.eletkor} éves.")

    def szinten(self):
        atlag = self.atlag()

        if atlag >= 3.5:
            return "Jó"
        elif atlag >= 2.5:
            return "Közepes"
        else:
            return "Gyenge"


# ===== Adatbekérés =====
nev = input("Add meg a diák nevét: ")
eletkor = int(input("Add meg a diák életkorát: "))

jegyek = []
db = int(input("Hány jegyet szeretnél megadni? "))

for i in range(db):
    jegy = int(input(f"{i+1}. jegy: "))
    jegyek.append(jegy)

# ===== Objektum létrehozása =====
diak = Diak(nev, eletkor, jegyek)

# ===== Eredmények =====
print()
diak.bemutatkozas()
print("Jegyek:", diak.jegyek)
print("Átlag:", round(diak.atlag(), 2))
print("Szint:", diak.szinten())