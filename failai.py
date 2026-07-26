from pathlib import Path


# with open("duomenys.txt", encoding="utf-8") as file:
#     tekstas = file.read()
#
#     print(tekstas)


# print("laba\tdiena")

# with open("duomenys.txt", encoding="utf-8") as file:
#     for line in file:
#         line = line.strip()
#         if line.endswith("s"):
#             line = line.upper()
#         print(line)

# with open("failai/duomenys.txt", "r+", encoding="utf-8") as file:
#     lines = file.readlines()
#     new_lines = []
#     for line in lines:
#         line = line.strip()
#         if line.endswith("s"):
#             line = line.upper()
#         new_lines.append(line)
#         file.writelines(new_lines)
#     print(new_lines)
#
# with open("/home/karina/python_mokymai/failai/duomenys1.txt", "w", encoding="utf-8") as file:
#     file.write("Laba diena")
#     file.write("\n")
#     file.write("Labas")
#
# path = Path("/home/karina/python_mokymai/failai/duomenys1.txt")
#
# directory = Path("failai")
# file_path = directory / "duomenys3.txt"
#
# if file_path.exists():
#     print(file_path)
# else:
#     print("failas neegzistuoja. Sukuriam")
#     file_path.touch()


# with open("duomenys1.txt", "a", encoding="utf-8") as file:
#     file.write("\nsveiki")

# with open("duomenys2.txt", "x", encoding="utf-8") as file:
#     file.write("\nlabas")
#
# path = Path("failai/data/duomenys.txt")
#
# print(path.stem)
#
# print(path.suffix)
#
# print(path.parent)
#
# path = Path("failai/data/naujas2")
#
# path.mkdir(exist_ok=True)
#
# path = Path("failai/data/csv/csv_data")
#
# path.mkdir(parents=True, exist_ok=True)

directory = Path("failai")

# for path in directory.iterdir():
#     if path.is_dir():
#         print("Katalogas: ", path)
#     if path.is_file():
#         print("Failas: ", path)

for path in directory.glob("*.csv"):
    print(path)

file_path = directory / "data" / "duomenys2.txt"

with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())
