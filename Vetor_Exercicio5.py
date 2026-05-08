numeros = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(numeros)):
    numero = input(f"Digite o {i + 1}º número: ")

    while not numero.isdigit():
        numero = input(f"Número inválido, digite o {i + 1}º número novamente: ")
    numeros[i] = int(numero)

contador = 0
for i in range(len(numeros)):
    if numeros[i] % 2 == 0:
        contador += 1

print(numeros)
print(f"o vetor tem {contador} números pares")