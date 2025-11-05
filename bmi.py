tomeg = int(input("Mekkora a tömeged (kg)? "))
magassag = int(input("Mekkora a magassag (cm)? "))/100
BMI = tomeg/(magassag*magassag)
print(f"A testtömeg indexed: {BMI}")
if BMI < 18.5 :
    print("Alulsúlyos vagy!")
    print("Optimális testsúly")
elif BMI >= 25 and BMI < 30 :  #1. feltétel:BMI >= 25 ÉS 2. feltétel: BMI < 30
    print("Túlsúlyos")
elif BMI >= 30 and BMI < 35 :
    print("Első fokú elhízás")
elif BMI >= 35 and BMI < 40 :
    print("Másodfokú elhízás")
else:
    print("Harmadfokú elhízás")