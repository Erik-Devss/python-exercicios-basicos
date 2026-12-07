def calcular_cedulas(valor):
    if valor < 2 or valor == 3:
        print("Não é possível sacar esse valor com as cédulas disponíveis.")
        return

    cedulas = [100, 50, 20, 10, 5, 2]
    restante = valor

    for c in cedulas:
        if c == 5 and restante % 2 == 0:
            qtd = 0
        else:
            qtd = restante // c
            if c == 5 and (restante % 5 == 1 or restante % 5 == 3):
                qtd = qtd - 1
        if qtd > 0:
            print(qtd, "cédula(s) de", c)
            restante = restante - (qtd * c)

valor = int(input("Digite o valor inteiro em reais: "))
calcular_cedulas(valor)