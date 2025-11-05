"""
szam = int(input("Kérek egy egész számot: "))
if szam == 0 :
    print("Nulla")
elif szam > 0 :
    print("Pozitiv szám")
elif szam < 0 :
    print("Negatív")
szam = int(input("Kérek egy számot: "))
if szam % 2 == 0:
    print(f"{szam} az Páros szám")
else:
    print(f"{szam} az Páratlan szám")
eletkor = int(input("Kérem a korodat: "))
if eletkor >= 18 :
    print(f"{eletkor} éves vagy, tehát szavazhatsz!")
else:
    print(f"{eletkor} éves vagy, nem szavazhatsz!")

szam1 = int(input("Kérem az első számot: "))
szam2 = int(input("Kérem a második számot: "))
szam3 = int(input("Kérem a harmadik számo: "))
if szam1 > szam2 > szam3:
    print(f"{szam1} (első) a legnagyobb")
elif szam1 < szam2 > szam3:
    print(f"{szam2} (második) a legnagyobb")
elif szam2 < szam3 > szam1:
    print(f"{szam3} (harmadik) a legnagyobb")

telepules = input("Mi a település neve? ")
lelekszam = int(input(f"Mennyi a {telepules} lélekszáma? "))
if lelekszam < 5000 :
    print(f"A {telepules} község")
elif lelekszam >= 5000 and lelekszam < 20000 :
    print(f"A {telepules} kisváros")
elif lelekszam >= 20000 and lelekszam < 100000 :
    print(f"A {telepules} középváros")
elif lelekszam >= 100000 and lelekszam < 1000000 :
    print(f"A {telepules} nagyváros")
elif lelekszam >= 1000000 :
    print("Metropolisz")
elif lelekszam == 0 :
    print("szellem város")
#kalandjáték
# email címem: robert.nagypal82@gmail.com
print("Egy sötét átok fenyegeti faludat. A legenda szerint csak az ősi amulett képes megtörni ezt az átkot. Te vagy az egyetlen, aki elég bátor, hogy elinduljon megkeresni. A hátizsákodban egy térkép, egy kenyérdarab és egy törött iránytű van.")
dontes = input("Merre indulsz? (A/B/C) ")
if dontes == "A" :
    print("2A. Az erdő mélyén")
    dontes2 = input("Egy öreg fa tövében titkos lejáratot találsz. (A/B) ")
    if dontes2 == "A" :
        print("3A. Titkos lejárat")
        print("Egy földalatti kamrában vagy. Egy kőtalapzaton ott van az amulett, de egy rejtvényvédi. Rejtvény: „Mi az, ami mindig jön, de sosem érkezik meg?”")
        dontes3 = input("A) A holnap vagy B) Az árnyék")
        if dontes3 == "A" :
            print("Kijutottál az erdőből")
    elif dontes2 == "B" :
        print("")
elif dontes == "B" :
    print("2B. A hegyek között")
    dontes2B = input("Egy barlangot találsz, ahonnan furcsa fény szűrődik ki. (A/B)")
    if dontes2B == "A" :

# bekér háromszög 3 oldalát a,b,c és :
 - létező háromszög-e ?
    - ha igen: derékszögű-e?
    - ha igen: egyenlő szárú-e?
    - akkor számold ki a:
        - kerületét
        - területét! """

import math
# from math import sqrt
a = int(input("Kérem a háromszög 'a' oldalát: "))
b = int(input("Kérem a háromszög 'b' oldalát: "))
c = int(input("Kérem a háromszög 'c' oldalát: "))
if a+b > c and a+c > b and b+c > a :
    print("Létező háromszög!")
    # derékszög vizsgálata pitagorasz tétellel
    if (a*a + b*b == c*c) or (a*a +c*c == b*b) or (b*b + c*c == a*a):
        print("Derékszögű háromszög!")
    if a==b or a==c or b==c:
        print("Egyenlő szárú háromszög!")
    kerulet = a+b+c
    print(f"A háromszög kerülete: {kerulet} ")
    s = (a + b + c) / 2  #Heron képlete
    terulet = math.sqrt(s * (s - a) * (s - b) * (s - c)) #területszámítás
    print(f"A háromszög területe: {terulet} ")
else:
    print("Nem létező háromszög!")



