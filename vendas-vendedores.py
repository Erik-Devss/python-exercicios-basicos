vendas = []
for i in range(5):
    linha = []
    for j in range(4):
        valor = float(input("Digite o valor da venda: "))
        linha.append(valor)
    vendas.append(linha)

totais_vendedores = []
for i in range(5):
    soma = 0
    for j in range(4):
        soma = soma + vendas[i][j]
    totais_vendedores.append(soma)
    print("Total do vendedor", i + 1, ":", soma)

totais_dias = []
for j in range(4):
    soma = 0
    for i in range(5):
        soma = soma + vendas[i][j]
    totais_dias.append(soma)
    print("Total do dia", j + 1, ":", soma)

maior_v = totais_vendedores[0]
idx_v = 0
for i in range(5):
    if totais_vendedores[i] > maior_v:
        maior_v = totais_vendedores[i]
        idx_v = i

maior_d = totais_dias[0]
idx_d = 0
for j in range(4):
    if totais_dias[j] > maior_d:
        maior_d = totais_dias[j]
        idx_d = j

print("Vendedor que mais vendeu: Vendedor", idx_v + 1)
print("Dia com maior venda total: Dia", idx_d + 1)