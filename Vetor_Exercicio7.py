numeros = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(numeros)):
    numero = input(f"Digite o {i + 1}° número: ")

    while not numero.isdigit():
        numero = input(f"Número inválido, digite o {i + 1}° número novamente: ")
    numeros[i] = int(numero)

maior = numeros[0]
indice_maior = 0

for i in range(len(numeros)):

    if numeros[i] > maior:
        maior = numeros[i]
        indice_maior = i

print(f"O vetor é {numeros}, o maior elemento é {maior} e ele se encontra no índice {indice_maior}")

