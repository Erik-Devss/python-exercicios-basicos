vendas = []
for i in range(6):
    linha = []
    for j in range(5):
        qtd = int(input("Quantidade vendida: "))
        linha.append(qtd)
    vendas.append(linha)

totais_prod = []
for i in range(6):
    soma = 0
    for j in range(5):
        soma = soma + vendas[i][j]
    totais_prod.append(soma)
    media_prod = soma / 5
    print("Produto", i + 1, "- Total:", soma, "- Média:", media_prod)

totais_dia = []
for j in range(5):
    soma = 0
    for i in range(6):
        soma = soma + vendas[i][j]
    totais_dia.append(soma)

maior_p = totais_prod[0]
idx_p = 0
for i in range(6):
    if totais_prod[i] > maior_p:
        maior_p = totais_prod[i]
        idx_p = i

maior_d = totais_dia[0]
idx_d = 0
for j in range(5):
    if totais_dia[j] > maior_d:
        maior_d = totais_dia[j]
        idx_d = j

print("Produto mais vendido: Produto", idx_p + 1)
print("Dia com maior quantidade total de vendas: Dia", idx_d + 1)