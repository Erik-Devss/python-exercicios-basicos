cinema = []
for i in range(5):
    linha = []
    for j in range(6):
        linha.append(0)
    cinema.append(linha)

fileira = int(input("Digite a fileira (0 a 4) ou -1 para encerrar: "))
while fileira != -1:
    cadeira = int(input("Digite a cadeira (0 a 5): "))
    if fileira >= 0 and fileira < 5 and cadeira >= 0 and cadeira < 6:
        if cinema[fileira][cadeira] == 0:
            cinema[fileira][cadeira] = 1
            print("Cadeira reservada com sucesso!")
        else:
            print("Cadeira já ocupada.")
    else:
        print("Posição inexistente.")
    fileira = int(input("Digite a fileira (0 a 4) ou -1 para encerrar: "))

print("\nMapa de ocupação:")
for linha in cinema:
    for cadeira in linha:
        print(cadeira, end=" ")
    print()