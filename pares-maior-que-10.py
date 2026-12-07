soma = 0
qtd = 0

for i in range(15):
    num = int(input("Digite um número inteiro: "))
    if num % 2 == 0:
        if num > 10:
            soma = soma + num
            qtd = qtd + 1

print("Soma dos pares especiais:", soma)
print("Quantidade de números somados:", qtd)
if qtd > 0:
    media = soma / qtd
    print("Média desses números:", media)