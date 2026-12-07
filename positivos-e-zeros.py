numeros = []
for i in range(12):
    num = int(input("Digite um número inteiro: "))
    numeros.append(num)

nova_lista = []
for num in numeros:
    if num >= 0:
        nova_lista.append(num)

print("Números positivos e zero:", nova_lista)