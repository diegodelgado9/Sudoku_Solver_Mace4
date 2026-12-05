import re

# Lee el archivo
with open("sudoku.out", "r") as file:
    text = file.read()

# Busca la función f1(_,_) con sus valores
match = re.search(r'function\(f1\(_,_\),\s*\[(.*?)\]\)', text, re.DOTALL)
if not match:
    print("❌ No se encontró la función f1(_,_) en el archivo.")
    exit()

# Extrae los números y conviértelos
values = list(map(int, match.group(1).replace("\n", "").split(",")))
if len(values) != 81:
    print(f"❌ La función no contiene 81 valores: tiene {len(values)}.")
    exit()

# Construye la matriz 9x9
sudoku = [[values[i * 9 + j] + 1 for j in range(9)] for i in range(9)]

# Imprime con separadores
for i, row in enumerate(sudoku):
    row_str = ""
    for j, val in enumerate(row):
        row_str += str(val) + " "
        if j % 3 == 2 and j < 8:
            row_str += "| "
    print(row_str.strip())
    if i % 3 == 2 and i < 8:
        print("-" * 21)

