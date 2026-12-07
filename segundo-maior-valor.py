numeros = []
for i in range(10):
    num = int(input("Digite um número inteiro: "))
    numeros.append(num)

maior = numeros[0]
for num in numeros:
    if num > maior:
        maior = num

segundo_maior = None
for num in numeros:
    if num != maior:
        if segundo_maior == None:
            segundo_maior = num
        elif num > segundo_maior:
            segundo_maior = num

if segundo_maior != None:
    print("O segundo maior valor é:", segundo_maior)
else:
    print("Não existe segundo maior valor.")