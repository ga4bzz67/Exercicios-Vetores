numeros = [0,0,0,0,0,0,0,0,0,0]

for i in range(len(numeros)):
    numeros[i] = float(input(f"Digite o {i}° número: "))

num_neg = 0
num_pos = 0
for i in range(len(numeros)):
    if numeros[i] < 0:
        num_neg += 1
    else:
        num_pos += numeros[i]


print(num_neg)
print(num_pos)