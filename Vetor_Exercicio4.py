A = [0,0,0,0,0,0,0,0]

for i in range(len(A)):
    numero = input(f"Digite o {i + 1}º número: ")

    while not numero.isdigit():
        numero = input(f"Digite o {i + 1}º número: ")
    A[i] = int(numero)

print(A)


X = input("Escolha um índice de 0 a 7: ")
while not X.isdigit() or int(X) < 0 or int(X) > 7:
    X = input("Número inválido, escolha um índice de 0 a 7: ")
X = int(X)

Y = input("Escolha um índice de 0 a 7: ")
while not Y.isdigit() or int(Y) < 0 or int(Y) > 7:
    Y = input("Número inválido, escolha um índice de 0 a 7 do segundo número: ")
Y = int(Y)

print(A[X] + A[Y])