# kaina = input("Įveskite kainą: ")
#
# kiekis = input("Įveskite kiekį: ")
#
# pinigai = input("kiek turit pinigų? ")
#
# suma = float(kaina) * int(kiekis)
#
# print(f"jūsų pasirinkto daikto kaina: {kaina}. Pasirinktas kiekis: {kiekis}. Bendra suma: {suma}")
#
# if float(pinigai) < suma:
#     print("Deja, jums pinigų neužtenka")
# else:
#     print("Pinigų turit pakankamai, galit pirkti.")


skaicius = int(input("Įveskite skaičių "))

if skaicius < 10:
    print("skaičius vienaženklis")

elif skaicius < 100:
    print("skaičius dviženklis")

elif skaicius < 1000:
    print("skaičius triženklis")

else:
    print("skaičius didesnis, nei triženklis")
