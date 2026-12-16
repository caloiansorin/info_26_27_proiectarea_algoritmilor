#Sorteaza folosind un sistem de intersectii, luam de exemplu 5, lastanga de el pot fi doar numerele mai mici, iar la dreapta doar numerele egale sau mai mari!
def adauga(arbore, numar):
    # Daca am ajuns pe un loc gol, cream nodul: [valoare, stanga, dreapta]
    if arbore is None:
        return [numar, None, None]

    # Daca numarul e mai mic, mergem in stanga (pozitia 1)
    if numar < arbore[0]:
        arbore[1] = adauga(arbore[1], numar)
    # Altfel, mergem in dreapta (pozitia 2)
    else:
        arbore[2] = adauga(arbore[2], numar)

    return arbore


def citeste_in_ordine(arbore):
    if arbore is None:
        return []
    #ca la Quick Sort: stanga + mijloc + dreapta
    return citeste_in_ordine(arbore[1]) + [arbore[0]] + citeste_in_ordine(arbore[2])

def tree_sort(arr):
    arbore = None

    #bagam pe rand toate numerele in arbore
    for numar in arr:
        arbore = adauga(arbore, numar)

    #citim arborele in ordine si returnam lista sortata
    return citeste_in_ordine(arbore)

numere = [5, 2, 8, 1, 3]
print(tree_sort(numere))