def este_sortata(arr):
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))

def cautare_binara_iterativa(arr, tinta):
    stanga = 0
    dreapta = len(arr) - 1

    while stanga <= dreapta:
        mijloc = (stanga + dreapta) // 2

        if arr[mijloc] == tinta:
            return mijloc
        elif arr[mijloc] < tinta:
            stanga = mijloc + 1
        else:
            dreapta = mijloc - 1

    return -1

date_intrare = input("Introdu numerele separate prin spatiu: ")
numere = [int(x) for x in date_intrare.split()]

if not este_sortata(numere):
    print("Atentie: Lista introdusa nu era sortata. O sortam automat...")
    numere.sort()
    print("Lista sortata:", numere)

valoare_cautata = int(input("Introdu numarul pe care vrei sa il cauti: "))
pozitie = cautare_binara_iterativa(numere, valoare_cautata)

if pozitie != -1:
    print(f"Elementul {valoare_cautata} a fost gasit la indexul {pozitie}.")
else:
    print(f"Elementul {valoare_cautata} nu exista in lista.")