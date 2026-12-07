matriz = []
for i in range(4):
    linha = []
    for j in range(4):
        valor = int(input("Digite um valor: "))
        linha.append(valor)
    matriz.append(linha)

for i in range(4):
    soma = 0
    for j in range(4):
        soma = soma + matriz[i][j]
    print("Linha", i + 1, ": soma =", soma)