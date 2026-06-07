adresai = {"Jonas": "Paukščių takas 456789", "Giedrė": "Vilniaus g. 123456", "Marijus": "Kaunas"}

print(adresai["Giedrė"])

zodynas = {"adresas": "Vilniaus g. 123456", 2: "Jonas", (1, 2, 3): "Marijus", 1.1: 5}

print(zodynas[(1, 2, 3)])

adresas1 = "Vilniaus g. 123456"

adresas2 = "Saulės gatvė"

raktas1 = "adresas"

zodynas[raktas1] = adresas2

zodynas["gyvenamoji vieta"] = adresas1

print(zodynas)

zodynas.update(adresai)

print(zodynas)

# print(zodynas["kažkas"])

print(zodynas.get("kažkas", "nėra"))

sarasas = [2, "Jonas", "kažkas", 9, "Marijus"]



for zodis in sarasas:
    print(zodynas.get(zodis, "nėra"), end=" ")

for zodis in sarasas:
    if zodis in zodynas:
        print(zodynas[zodis], end=" ")
    else:
        print("nėra", end=" ")


ar_yra = "kažkas" in zodynas

print(ar_yra)



