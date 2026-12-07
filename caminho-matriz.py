matriz = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0]
]

linha = 0
coluna = 0

comando = input("Digite o movimento (cima, baixo, esquerda, direita ou parar): ")

while comando != "parar":
    nova_linha = linha
    nova_coluna = coluna

    if comando == "cima":
        nova_linha = linha - 1
    elif comando == "baixo":
        nova_linha = linha + 1
    elif comando == "esquerda":
        nova_coluna = coluna - 1
    elif comando == "direita":
        nova_coluna = coluna + 1
    else:
        print("Comando inválido.")

    if nova_linha >= 0 and nova_linha < 5 and nova_coluna >= 0 and nova_coluna < 5:
        if matriz[nova_linha][nova_coluna] == 0:
            linha = nova_linha
            coluna = nova_coluna
            print("Posição atual:", linha, coluna)
            if linha == 4 and coluna == 4:
                print("Você chegou ao destino!")
                break
        else:
            print("Há um obstáculo nessa posição.")
    else:
        print("Movimento fora da matriz.")

    comando = input("Digite o movimento (cima, baixo, esquerda, direita ou parar): ")