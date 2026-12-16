#Sorteaza ca si cartile de joc, presupunem ca primul element este deja sortat si luam fiecare element pe rand si il comparam cu cele din fata lui
def insertion_sort(arr):
    for i in range(1, len(arr)):
        cheie = arr[i]
        j = i - 1
        #aici se face loc pentru cheie
        while j >= 0 and arr[j] > cheie:
            arr[j + 1] = arr[j]
            j = j - 1
        #aici se muta defapt cheia pe pozitia eliberata
        arr[j + 1] = cheie

    return arr

numere = [5, 2, 4, 1]
print(insertion_sort(numere))