A = [0,0,0,0,0,0,0,0,0,0]
B = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(A)):
    A[i] = float(input(f"Digite o número {i+1}: "))
    B[i] = A[i] ** 2

print(A)
print(B)