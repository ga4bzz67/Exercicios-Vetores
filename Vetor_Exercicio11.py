numeros = [0,0,0,0,0]

for i in range(len(numeros)):
    numero = input(f"Digite o {i + 1}° número: ")

    while not numero.isdigit():
        numero = input(f"Número inválido, digite o {i + 1}° número novamente: ")
    numeros[i] = int(numero)

maior = numeros[0]
menor = numeros[0]
indice_maior = 0
indice_menor = 0

for i in range(len(numeros)):
    if numeros[i] > maior:
        maior = numeros[i]
        indice_maior = i
    if numeros[i] < menor:
        menor = numeros[i]
        indice_menor = i

print(f"O índice do maior número é: {indice_maior} e o índice do menor é: {indice_menor}")