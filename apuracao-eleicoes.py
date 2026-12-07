votos_a = 0
votos_b = 0
votos_c = 0
votos_d = 0
nulos = 0

for i in range(30):
    voto = int(input("Digite o voto (1-A, 2-B, 3-C, 4-D): "))
    if voto == 1:
        votos_a = votos_a + 1
    elif voto == 2:
        votos_b = votos_b + 1
    elif voto == 3:
        votos_c = votos_c + 1
    elif voto == 4:
        votos_d = votos_d + 1
    else:
        nulos = nulos + 1

print("Candidato A:", votos_a)
print("Candidato B:", votos_b)
print("Candidato C:", votos_c)
print("Candidato D:", votos_d)
print("Votos nulos:", nulos)

totais = [votos_a, votos_b, votos_c, votos_d]
nomes = ["Candidato A", "Candidato B", "Candidato C", "Candidato D"]

maior = totais[0]
for v in totais:
    if v > maior:
        maior = v

vencedores = []
for i in range(4):
    if totais[i] == maior:
        vencedores.append(nomes[i])

if len(vencedores) > 1:
    print("Houve empate entre:", vencedores)
else:
    print("Vencedor:", vencedores[0])