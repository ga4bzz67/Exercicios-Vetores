A = [0,0,0,0,0,0,0,0,0,0]
B = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(A)):
    A[i] = float(input(f"Digite o {i+1}º número: "))
    B[i] = A[i] ** 2

print(A)
print(B)