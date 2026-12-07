def eh_primo(numero):
    if numero < 2:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True

numeros = []
for i in range(10):
    num = int(input("Digite um número inteiro: "))
    numeros.append(num)

print("Números primos digitados:")
for num in numeros:
    if eh_primo(num):
        print(num)