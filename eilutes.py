vardas = "Karina"

vardas_naujas = vardas.upper()

print(vardas)

print(vardas_naujas)

vardas = vardas.upper()

print(vardas)

print(vardas[2])

print(vardas[-1])

print(vardas[:3])

print(vardas[2:])

print(vardas[2:5:2])

print(vardas[::-1])

print(vardas.startswith("KA"))

print(vardas.endswith(".csv"))

print(vardas.replace("A", "O", 1))

print(vardas)

tekstas = "mano batai buvo du. vienas dingo, nerandu."

zodziai = tekstas.split()

print(zodziai)

zodziai2 = tekstas.split("a")

print(zodziai2)

sakiniai = tekstas.split('.')

print(sakiniai)

csv_eilute = "12,2,89,5,65,54"

sarasas = csv_eilute.split(",", 4)

print(sarasas)

for sakinys in sakiniai:
    print(sakinys.strip().capitalize())

sakiniai_sutvarkytas = [sakinys.strip().capitalize() for sakinys in sakiniai]

print(sakiniai_sutvarkytas)

naujas_tekstas = ". ".join(sakiniai_sutvarkytas)

print(naujas_tekstas)

zodis = "  batas "

print(zodis)

print(zodis.strip())

print(zodis.lstrip())

print(zodis.rstrip())

print(naujas_tekstas.strip(". "))

zodis = "'BaTas'"

print(zodis)

print(zodis.strip("'"))

print(zodis.lower())

print(naujas_tekstas.title())

print(naujas_tekstas.swapcase())


vieta = naujas_tekstas.find("x")
vieta2 = naujas_tekstas.find("x", vieta + 1)
print(vieta)
print(vieta2)

vieta = 0
while vieta != -1:
    vieta = naujas_tekstas.find("M", vieta)
    if vieta != -1:
        print(vieta)
        vieta += 1

vieta = naujas_tekstas.index("b")

print(vieta)

print(naujas_tekstas.count("d"))

print(naujas_tekstas.isdigit())

print("123".isdigit())

print("sdf".isalpha())

print("123.abc".isalnum())

print("1235".isnumeric())

print("   k".isspace())

print("LABAs".isupper())
print("Batas".islower())

print("r" in "batas")

vardas = "karina"

print("labas " + vardas)

print(f"labas {vardas}, kaip laikais?")

print("labas %s, kaip laikais?" % vardas)

print("labas {1}, kaip laikais? {0}".format(vardas, vieta))

print("batas" * 20)

print(sorted(vardas))

print(len(naujas_tekstas))

vardas_didziosiom = vardas.upper()

print(vardas)

print(vardas_didziosiom)