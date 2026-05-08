A = [0,0,0,0,0,0]

for i in range(len(A)):
    numero = input(f"Digite o {i + 1}º número: ")
    while not numero.isdigit():
        numero = input(f"Digite o {i + 1}º número novamente: ")
    A[i] = numero

print(A)