sarasas = [1, 5, 7, 2, 3, 12543]

sarasas_eiluciu = ["labas", "grazi", "diena", "šiandien", "rytoj irgi"]

sarasas_maisytas = ["labas", 123, 0.1, ["zodis", 2]]

print (sarasas)

print (sarasas[1])

print (sarasas_eiluciu[-1])

ilgis = len(sarasas_eiluciu)

print(ilgis)

sarasas_naujas = sarasas_eiluciu + sarasas_maisytas

print(sarasas_naujas)

sarasas_maisytas.append("kodas")

sarasas.pop()

print(sarasas)

sarasas.reverse()

print(sarasas)

print(sarasas_eiluciu[-2])

sarasas_dalinis = sarasas[2:4]

print(sarasas_dalinis)

sarasas_dalinis_2 = sarasas_naujas[2:10:2]

print(sarasas_dalinis_2)

print(sarasas_eiluciu[::-1])

sarasas.sort(reverse=True)

print(sarasas)

rikiuotas_sarasas = sorted(sarasas_eiluciu)

print(rikiuotas_sarasas)

print(sarasas_eiluciu)

a = input("įvesk žodį")

if a in sarasas_eiluciu:
    print("žodis yra sąraše")

