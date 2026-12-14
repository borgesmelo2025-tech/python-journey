numeros = []

for i in range(4):
    numero = float(input("Digite um número: "))
    numeros.append(numero)

media = sum(numeros) / len(numeros)
print(f"A média é: {media}")
