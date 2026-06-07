kaina = input("Įveskite kainą: ")


kiekis = input("Įveskite kiekį: ")

pinigai_gryni = input("kiek turit grynų pinigų? ")

pinigai_kortelej = input("kiek turit pinigų kortelej? ")

noriu_daikto = input("Ar norite daikto? ")

# paverčiam į skaičius ir sumuojam
suma = float(kaina) * int(kiekis)

print(
    f"jūsų pasirinkto daikto kaina: {kaina}. Pasirinktas kiekis: {kiekis}. Bendra suma: {suma}"
)

if (
    float(pinigai_gryni) >= suma or float(pinigai_kortelej) >= suma
) and noriu_daikto == "taip":
    print("nusipirkti galit")
else:
    print("pinigų nepakanka")


# skaicius = int(input("Įveskite skaičių "))
#
# if skaicius < 10:
#     print("skaičius vienaženklis")
#
# elif skaicius < 100:
#     print("skaičius dviženklis")
#
# elif skaicius < 1000:
#     print("skaičius triženklis")
#
# else:
#     print("skaičius didesnis, nei triženklis")
#
# print("Įveskite du sveikus teigiamus skaičius")
#
# a = input ("a: ")
# b = input ("b: ")
#
# if a >= 0 and b >= 0:
#     print("įvesta teisingai")
#


# todo: or, and etc
