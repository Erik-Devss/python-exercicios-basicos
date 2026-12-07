numeros = []
for i in range(10):
    num = int(input("Digite um número inteiro: "))
    numeros.append(num)

alvo = int(input("Digite o número que deseja contar: "))
contador = 0

for num in numeros:
    if num == alvo:
        contador = contador + 1

print("O número", alvo, "aparece", contador, "vezes na lista.")