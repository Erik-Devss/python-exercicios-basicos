def verificar_vencedor(m):
    for i in range(3):
        if m[i][0] == m[i][1] and m[i][1] == m[i][2] and m[i][0] != " ":
            return m[i][0]
        if m[0][i] == m[1][i] and m[1][i] == m[2][i] and m[0][i] != " ":
            return m[0][i]

    if m[0][0] == m[1][1] and m[1][1] == m[2][2] and m[0][0] != " ":
        return m[0][0]

    if m[0][2] == m[1][1] and m[1][1] == m[2][0] and m[0][2] != " ":
        return m[0][2]

    return "Nenhum"

tabuleiro = [
    ["X", "O", " "],
    [" ", "X", "O"],
    ["O", " ", "X"]
]

print("Vencedor:", verificar_vencedor(tabuleiro))