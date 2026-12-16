#Sortare similar cu bucket, doar ca aici avem mereu 10 galeti. Ia fiecare numar si il arunca in galeata corespunzatoare ultimei cifre din nr 120/90>galeata 0,
# 121,11>galeata 1, 222, 342> galeata 2, etc..., apoi face acelasi lucru cu urmatoarea cifra din nr 120>galeata 2, 90>galeata 9, etc, apoi la urmatoarea cifra din nr, etc...
def radix_sort(arr):
    if len(arr) == 0:
        return arr

    val_max = max(arr)
    exp = 1  # 1 = unitati, 10 = zeci, 100 = sute...

    #Vverificam daca cel mai mare numar mai are cifre ramase la pozitia curenta.
    while val_max // exp > 0:
        # 1. Cream 10 galeti goale (0-9)
        buckets = []
        for i in range(10):
            buckets.append([])

        #punem fiecare numar in galeata cifrei curente
        for x in arr:
            cifra = (x // exp) % 10
            buckets[cifra].append(x)

        #scoatem numerele din galeti inapoi in arr
        arr = []
        for bucket in buckets:
            for x in bucket:
                arr.append(x)

        #trecem la urmatoarea cifra (1 -> 10 -> 100)
        exp = exp * 10

    return arr

numere = [170, 45, 75, 90, 2]
print(radix_sort(numere))