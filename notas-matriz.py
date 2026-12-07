matriz = []
for i in range(4):
    linha = []
    for j in range(3):
        nota = float(input("Digite a nota: "))
        linha.append(nota)
    matriz.append(linha)

for i in range(4):
    soma = 0
    for j in range(3):
        soma = soma + matriz[i][j]
    media = soma / 3
    if media >= 7:
        print("Aluno", i + 1, "- Média:", media, "- Aprovado")
    else:
        print("Aluno", i + 1, "- Média:", media, "- Reprovado")