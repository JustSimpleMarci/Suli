
"""zipcode = str(input("Kérem az irányítószámát: "))
town = str(input("Kérem a lakhely szerinti várost: "))
streetname = str(input("Kérem a közterület nevét: "))
streetstyle = str(input("Közterület jellege: "))
housenumber = str(input("Házszám: "))
print(zipcode, town, streetname, streetstyle, housenumber, sep = " * ")
vnev1 = input("Az első vezetéknév? ")
vnev2 = input("A másodiik vezetéknév? ")
knev1 = input("Az első keresztnév? ")
knev2 = input("A második keresztnév? ")
print(vnev1, knev1)
print(vnev2, knev2)
print(vnev1, knev2)
print(vnev2, knev1)

ber = int(input("mennyi a havi fizetése? "))
eves = ber * 12
print("Éves bér: ", eves)
print(ber * 12, "az éves bér!") # kevesebb változó!


arfolyam = float(input("Euro árfolyama? "))
bevaltando = float(input("Hány forintot akarsz váltani? "))
print(bevaltando / arfolyam, "Eurót kapsz")

oldal1 = int(input("kérem a téglalap egyik oldalát "))
oldal2 = int(input("kérem a téglalap másik oldalát "))
print("A téglalap kerülete? ", (oldal1 * 2 + oldal2 * 2))
print("A téglalap területe? ", (oldal1 * oldal2))

#feladat: kör sugara -> kör kerülete, területe (2*r*pi , r*r*pi)

sugar = float(input("A kör sugara? "))
print("A kör területe:", sugar * sugar * 3.14)
print("A kör kerülete:", 2 * sugar * 3.14)

megtettut = int(input("A megtett út hossza: "))
ido = int(input("Utazási idő? "))
print("Az átlagsebesség: ", megtettut / ido, "km/h")


jutalom = int(input("Hány csillagot kapjon Béla? "))
print("Béla jutalma: ", jutalom * "*")

# escape karakterek:
#print("A szövegben egy idézőjel: \"idézőjel\" ")

#sortörés:
print("új sor: \n ujsor")
input("\t add meg a neved: \t ")
# backslash: \\

# matematikai műveletek:
# / osztás
print(10//4) # eltörli a tizedeseket
# % modulo csak a maradékot adaja vissza
print(10 % 4)

#Pitagorasz

import math
a = int(input("Befogó A: "))
b = int(input("Befogó B: "))
print(f"Az átfogó hossza = {math.sqrt(a * a + b * b) }")

#utiköltség

ut = float(input("MIlyen messze mész? "))
fogy = float(input("Mennyit fogyaszt az autó? "))
ar = float(input("Mennyibe kerül a benzin? "))
ossz = float(ut / fogy)

print(f"A {ut}km útra {ut / fogy} litert kell tankolni, ami {ossz * ar} forintba fog kerülni.")

#zodseges stand

alma = 230
szilva = 300
szolo = 260
print("Az alma ára: 230 \n mennyit szeretnél?:")
ar1 = float(input(" "))
print("A szilva ára: 300 \n mennyit szeretnél?:")
ar2 = float(input(" "))
print("A szőlő ára: 260 \n mennyit szeretnél?:" )
ar3 = float(input(" "))
print(f" Az alma ára: {ar1 * 230} \n a körte ára: {ar2 * 300} \n a szőlő ára: {ar3 * 260} \n Az összes fizetendő: {ar1 *230 + ar2 * 300 + ar3 * 260}")

hordo = int(input("Hordó térfogata literben?"))
kancso = int(input("Kancsó térfogata literben?"))
print(f"{hordo // kancso} Teli kancsó merhető ki. \n A hordóban {hordo % kancso} liter víz marad \n A hordó és kancsó hányadosa: {hordo / kancso}")

import math

name = input("Neve? ")
age = int(input("Korod? "))

if age > 100:
    print("Te már elmúltál 100 éves!")
elif age < 100 and age > 0:
    print(f"Szia {name} jelenleg: {age} éves vagy 100 éves leszel ekkor: \033[31m{2025 + (100-age)}\033[0m Sok Sikert!")
elif age < 0:
    print("Érvénytelen adat!")


amount = int(input("mennyi pénzt szeretne felvenni?"))
print(f"Az össszeget a következő címletekben tudja felvenni? \n 10.000 forintos címlet: {amount // 10000}: ")
amount = amount % 10000
print(f" 5.000 forintos címlet: {amount // 5000}: ")
amount = amount % 5000
print(f" 1.000 forintos címlet: {amount // 1000}: ")

#Pitagorasz tétel

import math

print("Pitagorasz tétel alkalmazása: átfogó kiszámítása")
while True:
   try:
      a = float(input("A oldal hossza?: "))
      if a <= 0:
         print("A befogó hossza nagyobb kell legyen nullánál.")
      else:
           break
   except ValueError:
      print("Kérem érvényes számot adjon meg!")

while True:
   try:
       b = float(input("B oldal hossza?: "))
       if b <= 0:
         print("A befogó hossza nagyobb kell legyen nullánál.")
       else:
           break
   except ValueError:
        print("Kérem érvényes számot adjon meg!")
befogok_negyzetosszege = a**2 + b**2
c = math.sqrt(befogok_negyzetosszege)
print("\n--- Eredmény ----")
print(f"Az első befogó (a) hossza: {a}")
print(f"A második befogó (b) hossza: {b}")
print(f"Az átfogó (c) hossza: {c:.4f} (négy tizedesjegy pontossággal)")


print(" ----- Testtömeg index (TTI/BMI) számítás: -----")
while True:
    try:
        suly_kg = float(input("Kérem a testsúlyt kilogrammban: "))
        if suly_kg <= 0:
            print("A testsúly nem lehet 0 vagy kisebb.")
        else:
            break
    except ValueError:
        print("Hibás adat!")
while True:
    try:
        magassag = float(input("Kérem adja meg a magasságát méterben"))
        if magassag <= 0:
            print("A magasság nem lehet 0 vagy kisebb!")
        else:
            break
    except ValueError:
        print("Hibás kimenet")
tti = suly_kg / (magassag ** 2)
if tti <= 18.5:
    kategoria = "Sovány"
elif 18.5 <= tti < 25:
    kategoria = "Egészséges"
elif 25 <= tti < 30:
    kategoria = "túlsúlyos"
elif 30 <= tti < 35:
    kategoria = "I. fokú elhízás"
else:
    kategoria = "Nagyon súlyos"
print("\n ----Eredmények ---")
print(f"testsúly: {suly_kg}")
print(f"Magasság: {magassag}")
print(f"A testtömeg index értéke: {tti:.2f}")
print(f"Kategória: {kategoria}")
print("----------------")


#  14. eszköz üzemideje:

while True:
    try:
        uzemido = int(input("Kérem az eszköz üzemidejét másodpercben: "))
        if uzemido < 0:
            print("Az üzemidő nem lehet negatív!")
        else:
            break
    except ValueError:
        print("Adjon meg helyes értéket!")

print(f"Az eszköz üzemideje: {uzemido // 3600} óra {(uzemido % 3600) // 60} perc {(uzemido % 3600) % 60}")

while True:
    try:
        ut_hossza = float(input("Kérem az út hosszát (km): "))
        if ut_hossza <0:
            print("Az út hossza nem lehet nullánál kisbb!")
        else:
            break
    except ValueError:
        print("Adjon meg helyes értéket!")
while True:
    try:
        fogyasztas = float(input("Adja meg az autó fogyasztását: (liter)"))
        if fogyasztas < 0:
            print("Az fogyazstás nem lehet nullánál kisebb!")
        else:
            break
    except ValueError:
        print("Adjon meg helyes értéket!")
while True:
    try:
        uzemanyag_ara = float(input("Adja meg a benzin árát: (forint)"))
        if uzemanyag_ara < 0:
            print("Az üzemanyag áraq nem lehet nullánál kisebb!")
        else:
          break
    except ValueError:
        print("Adjon meg helyes értéket!")
koltseg = (ut_hossza * fogyasztas * uzemanyag_ara) / 100

print(f"\n  A megtett út: {ut_hossza} Az üzemanyag ára: {uzemanyag_ara} Az autó fogyasztása: {fogyasztas} Az útra {koltseg} forint térítés jár")

#16 fagy

kulso_homerseklet = float(input("Kérem a külső hőmérsékletet: "))
if kulso_homerseklet < 0:
    print("Fagy odakint!")
else:
    print("Jó az idő")

valasz = str(input("Szeretsz programozni? (igen / nem): "))
valasz = valasz.strip()
print(valasz)
valasz = valasz.lower()
print(valasz)

if valasz == "igen":
    print("Csak így tovább")
elif valasz == "nem":
    print("Hát te bajod")
else:
    print("rossz válasz")"""

























