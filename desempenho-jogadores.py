def calcular_totais(matriz):
    totais = []
    for i in range(6):
        soma = 0
        for j in range(5):
            soma = soma + matriz[i][j]
        totais.append(soma)
    return totais

def calcular_medias(matriz):
    medias = []
    for i in range(6):
        soma = 0
        for j in range(5):
            soma = soma + matriz[i][j]
        medias.append(soma / 5)
    return medias

def jogador_maior_total(totais):
    maior = totais[0]
    indice = 0
    for i in range(len(totais)):
        if totais[i] > maior:
            maior = totais[i]
            indice = i
    return indice

def partida_maior_pontuacao(matriz):
    maior = 0
    partida_idx = 0
    for j in range(5):
        soma_partida = 0
        for i in range(6):
            soma_partida = soma_partida + matriz[i][j]
        if j == 0 or soma_partida > maior:
            maior = soma_partida
            partida_idx = j
    return partida_idx

def acima_media_geral(medias):
    soma = 0
    for m in medias:
        soma = soma + m
    media_geral = soma / len(medias)

    acima = []
    for i in range(len(medias)):
        if medias[i] > media_geral:
            acima.append(i + 1)
    return acima

pontos = []
for i in range(6):
    linha = []
    for j in range(5):
        p = int(input("Digite os pontos: "))
        linha.append(p)
    pontos.append(linha)

totais = calcular_totais(pontos)
medias = calcular_medias(pontos)
melhor_jog = jogador_maior_total(totais)
melhor_part = partida_maior_pontuacao(pontos)
destaques = acima_media_geral(medias)

print("\n--- RELATÓRIO ---")
for i in range(6):
    print("Jogador", i + 1, "- Total:", totais[i], "- Média:", medias[i])
print("Jogador com maior pontuação total: Jogador", melhor_jog + 1)
print("Partida com maior pontuação geral: Partida", melhor_part + 1)
print("Jogadores com média acima da média geral:", destaques)