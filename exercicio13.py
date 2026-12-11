numeros = []

for i in range(5):
    numero = float(input("Digite um número: "))
    numeros.append(numero)

maior = max(numeros)
print(f"O maior número é: {maior}")
