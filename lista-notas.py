notas = []

for i in range(10):
    nota = float(input(f"Digite a nota {i + 1}: "))
    notas.append(nota)

soma = 0

for nota in notas:
    soma = soma + nota
media = soma / len(notas)

maior = notas[0]
menor = notas[0]

for nota in notas:
    if nota > maior:
        maior = nota
    if nota < menor:
        menor = nota

acima_media = 0
abaixo_de5 = 0

for nota in notas:
    if nota > media:
        acima_media = acima_media + 1
    if nota < 5:
        abaixo_de5 = abaixo_de5 + 1

print(f"A média das notas é: {media:.2f}")
print(f"A maior nota é: {maior:.2f}")
print(f"A menor nota é: {menor:.2f}")
print(f"Quantidade de notas acima da média: {acima_media}")
print(f"Quantidade de notas abaixo de 5: {abaixo_de5}")