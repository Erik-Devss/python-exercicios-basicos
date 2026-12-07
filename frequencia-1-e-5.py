c1 = 0
c2 = 0
c3 = 0
c4 = 0
c5 = 0

for i in range(10):
    num = int(input("Digite um número de 1 a 5: "))
    if num == 1:
        c1 = c1 + 1
    elif num == 2:
        c2 = c2 + 1
    elif num == 3:
        c3 = c3 + 1
    elif num == 4:
        c4 = c4 + 1
    elif num == 5:
        c5 = c5 + 1

print("Número 1 apareceu", c1, "vezes")
print("Número 2 apareceu", c2, "vezes")
print("Número 3 apareceu", c3, "vezes")
print("Número 4 apareceu", c4, "vezes")
print("Número 5 apareceu", c5, "vezes")