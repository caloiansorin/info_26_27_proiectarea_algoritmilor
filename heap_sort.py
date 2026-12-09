if maxim != i:
        a[i], a[maxim] = a[maxim], a[i]
        heapify(a, n, maxim)


def heap_sort(a):
    n = len(a)

# Construim Max Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

# Sortam vectorul
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)


a = [4, 10, 3, 5, 1]
heap_sort(a)
print(a)