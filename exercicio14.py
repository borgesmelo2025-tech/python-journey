numeros = []

for i in range(5):
    numero = float(input("Digite um número: "))
    numeros.append(numero)

menor = min(numeros)
print(f"O menor número é: {menor}")
