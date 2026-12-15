lista = [1, 8, 3, 6, 9, 5, 7, 4]
maxim = max(lista)
pozitie = 1

while maxim // pozitie > 0:
    cosuri = [[] for i in range(10)]

    for numar in lista:
        cifra = (numar // pozitie) % 10
        cosuri[cifra].append(numar)

    lista = []

    for i in range(10):
        for numar in cosuri[i]:
            lista.append(numar)

    pozitie *= 10

print(lista)