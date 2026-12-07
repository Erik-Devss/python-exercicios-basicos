def eh_identidade(matriz):
    for i in range(3):
        for j in range(3):
            if i == j:
                if matriz[i][j] != 1:
                    return False
            else:
                if matriz[i][j] != 0:
                    return False
    return True

matriz = []
for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input("Digite um número inteiro: "))
        linha.append(valor)
    matriz.append(linha)

if eh_identidade(matriz):
    print("É uma matriz identidade.")
else:
    print("Não é uma matriz identidade.")