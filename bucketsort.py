lista = [1, 8, 3, 6, 9, 5, 7, 4]
n = len(lista)
bucket = [[] for i in range(n)]
for i in range(n):
    index = lista[i] - 1
    bucket[index].append(lista[i])
lista = []
for i in range(n):
    for j in bucket[i]:
        lista.append(j)

print(lista)