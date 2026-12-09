def _heapify(arr: list, n: int, i: int) -> None:
    """Menține proprietatea de max-heap pentru subarborele cu rădăcina la indexul i."""
    cel_mai_mare = i
    stanga = 2 * i + 1
    dreapta = 2 * i + 2

    if stanga < n and arr[stanga] > arr[cel_mai_mare]:
        cel_mai_mare = stanga

    if dreapta < n and arr[dreapta] > arr[cel_mai_mare]:
        cel_mai_mare = dreapta

    if cel_mai_mare != i:
        arr[i], arr[cel_mai_mare] = arr[cel_mai_mare], arr[i]
        _heapify(arr, n, cel_mai_mare)


def heap_sort(arr: list) -> list:
    """Sortează o listă folosind Heap Sort și returnează o listă nouă sortată."""
    a = arr[:]
    n = len(a)

    # Construiește max-heap-ul inițial
    for i in range(n // 2 - 1, -1, -1):
        _heapify(a, n, i)

    # Extrage elementele unul câte unul de la final
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        _heapify(a, i, 0)

    return a


# Exemplu de utilizare
date_heap = [12, 11, 13, 5, 6, 7]
print("Heap Sort:", heap_sort(date_heap))