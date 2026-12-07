numeros = []
for i in range(10):
    num = int(input("Digite um número inteiro: "))
    numeros.append(num)

maior_seq = 1
seq_atual = 1

for i in range(1, len(numeros)):
    if numeros[i] > numeros[i - 1]:
        seq_atual = seq_atual + 1
        if seq_atual > maior_seq:
            maior_seq = seq_atual
    else:
        seq_atual = 1

print("Tamanho da maior sequência crescente consecutiva:", maior_seq)