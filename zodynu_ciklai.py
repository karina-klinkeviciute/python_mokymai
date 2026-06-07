adresai = {"Jonas": "Paukščių takas 456789", "Giedrė": "Vilniaus g. 123456", "Marijus": "Kaunas"}

for adresas in adresai:
    print(adresas)

for adresas in adresai:
    print(adresai[adresas])

for adresas in adresai.values():
    print(adresas)

for adresas in adresai.items():
    print(adresas)
    print(f"{adresas[0]} gyvena {adresas[1]}")

