lista=[1, 8, 3, 6, 9, 5, 7, 4]
n=len(lista)

for i in range(n//2 - 1, -1, -1):
    while True:
        j = 2 * i + 1
        if j >= n:
            break
        if j + 1 < n and lista[j] < lista[j + 1]:
            j = j + 1
        if lista[i] < lista[j]:
            lista[i], lista[j] = lista[j], lista[i]
            i = j
        else:
            break

for i in range(n - 1, 0, -1):
    lista[0], lista[i] = lista[i], lista[0]
    j = 0

    while True:
        k = 2 * j + 1
        if k >= i:
            break
        if k + 1 < i and lista[k] < lista[k + 1]:
            k = k + 1
        if lista[j] < lista[k]:
            lista[j], lista[k] = lista[k], lista[j]
            j = k
        else:
            break

print(lista)