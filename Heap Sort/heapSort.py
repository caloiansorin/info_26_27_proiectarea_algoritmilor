#Sorteaza ca o piramida, in care cel mai mare numar este mereu in varf, iar copii lui nu pot fi niciodata mai mari decat el. Se sorteaza de la cel mai mare,
#se trece pe ultima pozitie, apoi se ignora pozitia respectiva si se repeta pana cand se termina sirul.
def heapify(arr, n, i):
    cel_mai_mare = i
    stanga = 2 * i + 1
    dreapta = 2 * i + 2

    #verificam daca copilul stang exista si e mai mare decat parintele
    if stanga < n and arr[stanga] > arr[cel_mai_mare]:
        cel_mai_mare = stanga

    #verificam daca copilul drept exista si e mai mare decat maximul curent
    if dreapta < n and arr[dreapta] > arr[cel_mai_mare]:
        cel_mai_mare = dreapta

    #daca unul din copii a fost mai mare, facem schimb si continuam in jos
    if cel_mai_mare != i:
        arr[i], arr[cel_mai_mare] = arr[cel_mai_mare], arr[i]
        heapify(arr, n, cel_mai_mare)

def heap_sort(arr):
    n = len(arr)

    #construim Max-Heap-ul (pornim de la ultimul parinte spre varf)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    #mutam pe rand varful (maximul) la final si refacem heap-ul
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr

numere = [4, 10, 3, 5, 1]
print(heap_sort(numere))