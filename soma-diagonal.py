matriz = []
for i in range(4):
    linha = []
    for j in range(4):
        valor = int(input("Digite um número inteiro: "))
        linha.append(valor)
    matriz.append(linha)

soma_diagonal = 0
for i in range(4):
    soma_diagonal = soma_diagonal + matriz[i][i]

print("Soma da diagonal principal:", soma_diagonal)