nomes = []
quantidades = []

for i in range(12):
    nome = input("Nome do produto: ")
    qtd = int(input("Quantidade em estoque: "))
    nomes.append(nome)
    quantidades.append(qtd)

print("\nProdutos com estoque menor que 5:")
for i in range(len(nomes)):
    if quantidades[i] < 5:
        print(nomes[i])

maior_qtd = quantidades[0]
maior_nome = nomes[0]
menor_qtd = quantidades[0]
menor_nome = nomes[0]
total = 0

for i in range(len(nomes)):
    if quantidades[i] > maior_qtd:
        maior_qtd = quantidades[i]
        maior_nome = nomes[i]
    if quantidades[i] < menor_qtd:
        menor_qtd = quantidades[i]
        menor_nome = nomes[i]
    total = total + quantidades[i]

print("Produto com maior estoque:", maior_nome, "-", maior_qtd)
print("Produto com menor estoque:", menor_nome, "-", menor_qtd)
print("Quantidade total de itens no estoque:", total)