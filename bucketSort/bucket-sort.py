def insertion_sort(galeata):
    for i in range(1, len(galeata)):
        cheie = galeata[i]
        j = i - 1
        while j >= 0 and galeata[j] > cheie:
            galeata[j + 1] = galeata[j]
            j -= 1
        galeata[j + 1] = cheie

def bucket_sort(arr):
    n = len(arr)
    if n <= 1:
        return arr

    valoare_minima = min(arr)
    valoare_maxima = max(arr)

    if valoare_minima == valoare_maxima:
        return arr

    galeti = [[] for _ in range(n)]
    interval = (valoare_maxima - valoare_minima) / n

    for numar in arr:
        index_galeata = int((numar - valoare_minima) / interval)
        if index_galeata == n:
            index_galeata -= 1
        galeti[index_galeata].append(numar)

    index_rezultat = 0
    for galeata in galeti:
        insertion_sort(galeata)
        for numar in galeata:
            arr[index_rezultat] = numar
            index_rezultat += 1

    return arr

date_intrare = input("Introdu numerele separate prin spațiu: ")
numere = [float(x) for x in date_intrare.split()]

print("Lista inițială:", numere)
bucket_sort(numere)
print("Lista sortată:", numere)