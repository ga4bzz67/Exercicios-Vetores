notas = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

for i in range(len(notas)):
    nota = input(f"Digite a {i + 1}ª nota: ")

    while not nota.isdigit():
        nota = input(f"Nota inválida, digite a {i + 1}ª nota novamente: ")
    notas[i] = int(nota)

total = 0
for i in range(len(notas)):
    total += notas[i]

media = total / len(notas)
print(f"A média das notas é {media}")