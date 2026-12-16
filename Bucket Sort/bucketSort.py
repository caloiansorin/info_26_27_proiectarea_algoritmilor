#Sorteaza pe grupuri, 0-9, 10-19, 20-29, 30-39, 40-49, punem numerele din sir in grupul potrivit, apoi le sortam in functie de marime si ulterior le lipim.
def bucket_sort(arr):
    if len(arr) == 0:
        return arr
    #n galeti egale cu elementele din sir
    n = len(arr)
    val_max = max(arr)

    #facem n galeti (o lista de liste goale)
    buckets = []
    for i in range(n):
        buckets.append([])

    #punem fiecare element in galeata lui
    for x in arr:
        #calculeaza in ce galeata trebuie sa intre fiecare valoare
        index = int(x * n / (val_max + 1))
        #adauga in galeata corecta
        buckets[index].append(x)

    #sortam fiecare galeata si lipim rezultatul
    rezultat = []
    for bucket in buckets:
        #sorteaza fiecare sir din interiorul sirului mare
        bucket.sort()
        for x in bucket:
            #toarna numerele din siruri in ordine
            rezultat.append(x)

    return rezultat

numere = [49, 18, 35, 12, 42]
print(bucket_sort(numere))