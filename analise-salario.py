def analisar_salarios(lista):
    maior = lista[0]
    menor = lista[0]
    soma = 0

    for salario in lista:
        if salario > maior:
            maior = salario
        if salario < menor:
            menor = salario
        soma = soma + salario

    media = soma / len(lista)
    acima = 0
    for salario in lista:
        if salario > media:
            acima = acima + 1

    return maior, menor, media, acima

salarios = []
for i in range(10):
    s = float(input("Digite o salário: "))
    salarios.append(s)

maior_s, menor_s, media_s, qtd_acima = analisar_salarios(salarios)
print("Maior salário:", maior_s)
print("Menor salário:", menor_s)
print("Média salarial:", media_s)
print("Funcionários acima da média:", qtd_acima)