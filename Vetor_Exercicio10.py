A = [0,0,0,0,0]

for i in range(len(A)):
    numero = input(f"Digite o {i + 1}° número: ")

    while not numero.isdigit():
        numero = input(f"Número inválido, digite o {i + 1}° número novamente")
    A[i] = int(numero)

maior = A[0]
menor = A[0]

for i in range(len(A)):
    if A[i] > maior:
        maior = A[i]
    
    if A[i] < menor:
        menor = A[i]

total = 0
for i in range(len(A)):
    total += A[i]

média = total / len(A)
print(f"Valores lidos: {A}, Maior número: {maior}, Menor número: {menor}, Média dos números: {média}")