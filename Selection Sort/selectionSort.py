#Cel mai simplu, cauta in lista cel mai mic numar si il pune pe locul lui in fata, apoi se ignora pozitia respectiva si se repeta pana se termina sirul
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        index_min = i

        for j in range(i + 1, n):
            if arr[j] < arr[index_min]:
                index_min = j

        temp = arr[i]
        arr[i] = arr[index_min]
        arr[index_min] = temp

    return arr

numere = [6, 2, 8, 1]
print(selection_sort(numere))