matriz = []
for i in range(4):
    linha = []
    for j in range(5):
        valor = int(input("Digite um número inteiro: "))
        linha.append(valor)
    matriz.append(linha)

maior_soma = 0
for j in range(5):
    maior_soma = maior_soma + matriz[0][j]
linha_vencedora = 0

for i in range(1, 4):
    soma_linha = 0
    for j in range(5):
        soma_linha = soma_linha + matriz[i][j]
    if soma_linha > maior_soma:
        maior_soma = soma_linha
        linha_vencedora = i

print("Linha com maior soma:", linha_vencedora)
print("Soma dessa linha:", maior_soma)