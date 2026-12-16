#Sortarea cu pivot, ca merge doar ca luam un pivot(primul element) si sortam in functie de el
def quick_sort(arr):
    if len(arr) < 2:
        return arr

    pivot = arr[0]
    stanga = []
    dreapta = []

    for x in arr[1:]:
        if x <= pivot:
            stanga.append(x)
        else:
            dreapta.append(x)

    return quick_sort(stanga) + [pivot] + quick_sort(dreapta)

numere = [5, 2, 8, 1, 6]
print(quick_sort(numere))