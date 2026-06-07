import random

a = 0
b = 1

while a < 10:
    print(a)
    c = b
    b = b + a
    a = c

skaicius = 5

while True:
    print("Labas")
    skaicius = skaicius + 1
    if skaicius > 100:
        break

print("Skaičių spėjimo žaidimas")

# teisingas_skaicius = random.randint(1, 10)
#
# while True:
#     print("Įvesk skaičių: ")
#     spejimas = int(input())
#     if spejimas == teisingas_skaicius:
#         print("Atspėjai!")
#         break
#     print("Neatspėjai... Bandyk dar kartą")


while True:
    teisingas_skaicius = random.randint(1, 10)

    print("Įvesk skaičių: ")
    spejimas = int(input())

    while spejimas != teisingas_skaicius:
        print("Neatspėjai... Bandyk dar kartą")
        if spejimas > teisingas_skaicius:
            print("skaičius mažesnis")
        else:
            print("skaičius didesnis")
        print("Įvesk skaičių: ")
        spejimas = int(input())

    print("Atspėjai!")
    ar_nori_dar = input("Ar nori žaisti dar kartą? (t/n)")
    if ar_nori_dar == "n":
        break
