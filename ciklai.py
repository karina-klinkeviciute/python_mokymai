# sarasas = [1, 2, -6, 5, 8, 12, 1]
#
import random

sarasas2 = [random.randint(1, 100) for _ in range(50)]

#
# for item in sarasas:
#     if item < 0:
#         print("neigiamų skaičių yra.")
#         break
#
#
# for item in sarasas:
#     kvadratas = item * item
#     print(kvadratas)
#
# #
# prekiu_info = [
#     ["TV", 1000, 10],
#     ["Laptops", 10000, 100000],
#     ["Kompiuteriai", 2000, 5],
#     ["Telefonai", 1000, 10000000],
# ]
#
# for preke in prekiu_info:
#     print(f"pavadinimas: {preke[0]}, kaina: {preke[1]}, kiekis: {preke[2]}")
#     if preke[2] < 100:
#         print("reikia papildyti")
# #
# # for i in sarasas:
# #     print(i)
# #     if i < 0:
# #         print("sąraše yra neigiamų skaičių")
# #         break
# #
# # for i in sarasas:
# #     print(i)
# #     if i <= 0:
# #         continue
# #
# #     square_root = i**0.5
# #
# # for i in sarasas:
# #     print(i)
# #     if i > 0:
# #         square_root = i**0.5
# #
# n = 60
#
# for i in range(2, n + 1, 5):
#     print(i)
#
# for i in range(10):
#     kvadratas = i * i
#     print(kvadratas)
#
# skaicius = input("ivesk skaiciu: ")
#
# for i in range(1, int(skaicius) + 1):
#
#     for j in range(1, 11):
#         print(i * j, end=" ")
#     print()

print(sarasas2)

# print("puslapis: ")

puslapio_dydis = 10


# puslapis = input("iveskite puslapi: ")


puslapis = 1
puslapis = int(puslapis)
print("kitas puslapis - n, ankstesnis - p")
print("išeiti - q")

while True:
    print(f"puslapis: {puslapis}")

    for i in range((puslapis - 1) * puslapio_dydis, puslapis * puslapio_dydis):
        print(sarasas2[i])

    veiksmas = input()
    if veiksmas == "n":
        puslapis = puslapis + 1

    if veiksmas == "p":
        puslapis = puslapis - 1

    if veiksmas == "q":
        break
