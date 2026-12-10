numeros = []

for i in range(5):
    numero = float(input("Adicione o número aqui: "))
    numeros.append(numero)

soma = sum(numeros)
print(f"A soma dos números é igual a {soma}")
print("Lista:", numeros)
