def situacao_aluno(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

nomes = []
medias = []
situacoes = []

for i in range(8):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    media = float(input(f"Digite a média do aluno {i + 1}: "))
    sit = situacao_aluno(media)
    nomes.append(nome)
    medias.append(media)
    situacoes.append(sit)

for i in range(8):
    print(f"Aluno: {nomes[i]}, Média: {medias[i]:.2f}, Situação: {situacoes[i]}")