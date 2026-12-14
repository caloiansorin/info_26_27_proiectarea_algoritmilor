def heapify(arr, dimensiune_heap, radacina):
    cel_mai_mare = radacina
    stanga = 2 * radacina + 1
    dreapta = 2 * radacina + 2

    if stanga < dimensiune_heap and arr[stanga] > arr[cel_mai_mare]:
        cel_mai_mare = stanga

    if dreapta < dimensiune_heap and arr[dreapta] > arr[cel_mai_mare]:
        cel_mai_mare = dreapta

    if cel_mai_mare != radacina:
        arr[radacina], arr[cel_mai_mare] = arr[cel_mai_mare], arr[radacina]
        heapify(arr, dimensiune_heap, cel_mai_mare)

def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for portiune_nesortata in range(n - 1, 0, -1):
        arr[0], arr[portiune_nesortata] = arr[portiune_nesortata], arr[0]
        heapify(arr, portiune_nesortata, 0)

    return arr

date_intrare = input("Introdu numerele separate prin spatiu: ")
numere = [int(x) for x in date_intrare.split()]

print("Lista initiala:", numere)
heap_sort(numere)
print("Lista sortata:", numere)