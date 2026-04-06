num = int(input("Deseja ver a tabuada de qual número? "))

print(f"Tabuada do {num}:")
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")