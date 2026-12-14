numeros = []

for i in range(5):
    numero = float(input("Adicione o numero desejado aqui: "))
    numeros.append(numero)

contador = 0
for numero in numeros:
    if numero > 10:
        contador += 1

print(f"Quantidade de números maiores que 10: {contador}")
