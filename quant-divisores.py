def quantidade_divisores(numero):
    divisores = 0
    for i in range(1, numero + 1):
        if numero % i == 0:
            divisores = divisores + 1
    return divisores

n = int(input("Digite um número inteiro positivo: "))
print("Quantidade de divisores:", quantidade_divisores(n))