matriz = []
for i in range(5):
    linha = []
    for j in range(5):
        valor = int(input("Digite um número inteiro: "))
        linha.append(valor)
    matriz.append(linha)

maior = matriz[0][0]
linha_maior = 0
coluna_maior = 0

for i in range(5):
    for j in range(5):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
            linha_maior = i
            coluna_maior = j

print("Maior valor:", maior)
print("Linha:", linha_maior, "| Coluna:", coluna_maior)