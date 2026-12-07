idades = []
for i in range(15):
    idade = int(input("Digite a idade: "))
    idades.append(idade)

menores = 0
adultos = 0
idosos = 0
soma = 0
maior = idades[0]
menor = idades[0]

for idade in idades:
    if idade < 18:
        menores = menores + 1
    elif idade <= 59:
        adultos = adultos + 1
    else:
        idosos = idosos + 1

    soma = soma + idade
    if idade > maior:
        maior = idade
    if idade < menor:
        menor = idade

media = soma / len(idades)

print("Menores de idade:", menores)
print("Adultos:", adultos)
print("Idosos:", idosos)
print("Média das idades:", media)
print("Maior idade:", maior)
print("Menor idade:", menor)