def inverter_lista(lista):
    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    return invertida

valores = [1, 2, 3, 4, 5]
print("Lista invertida:", inverter_lista(valores))