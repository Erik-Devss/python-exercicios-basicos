nomes = []
pontos = []

for i in range(8):
    nome = input("Nome do time: ")
    pts = int(input("Pontuação do time: "))
    nomes.append(nome)
    pontos.append(pts)

maior = pontos[0]
for p in pontos:
    if p > maior:
        maior = p

campeoes = []
soma = 0
for i in range(8):
    soma = soma + pontos[i]
    if pontos[i] == maior:
        campeoes.append(nomes[i])

media = soma / 8

print("Campeão(ões):", campeoes)
if len(campeoes) > 1:
    print("Houve empate na maior pontuação.")
else:
    print("Não houve empate na maior pontuação.")

print("Times acima da média:")
for i in range(8):
    if pontos[i] > media:
        print(nomes[i])

print("Times abaixo da média:")
for i in range(8):
    if pontos[i] < media:
        print(nomes[i])