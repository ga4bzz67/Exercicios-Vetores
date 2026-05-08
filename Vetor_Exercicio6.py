numeros = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(numeros)):
    numero = input(f"Digite o {i + 1}º número: ")

    while not numero.isdigit():
        numero = input(f"Número inválido, digite o {i + 1}º número novamente: ")
    numeros[i] = int(numero)

maior = numeros[0]
menor = numeros[0]

for i in range(len(numeros)):

    if numeros[i] > maior:
        maior = numeros[i]

    if numeros[i] < menor:
        menor = numeros[i]

print(f"Maior número: {maior}")
print(f"Menor número: {menor}")