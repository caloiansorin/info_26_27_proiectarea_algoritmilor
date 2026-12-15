class Nod:
    def __init__(self, valoare):
        self.valoare = valoare
        self.stanga = None
        self.dreapta = None

def insereaza_in_arbore(radacina, valoare):
    if radacina is None:
        return Nod(valoare)

    if valoare < radacina.valoare:
        radacina.stanga = insereaza_in_arbore(radacina.stanga, valoare)
    else:
        radacina.dreapta = insereaza_in_arbore(radacina.dreapta, valoare)

    return radacina

def parcurgere_inordine(radacina, rezultat):
    if radacina is not None:
        parcurgere_inordine(radacina.stanga, rezultat)
        rezultat.append(radacina.valoare)
        parcurgere_inordine(radacina.dreapta, rezultat)

def tree_sort(arr):
    if not arr:
        return arr

    radacina = None
    for numar in arr:
        radacina = insereaza_in_arbore(radacina, numar)

    rezultat = []
    parcurgere_inordine(radacina, rezultat)
    
    arr[:] = rezultat
    return arr

date_intrare = input("Introdu numerele separate prin spatiu: ")
numere = [int(x) for x in date_intrare.split()]

print("Lista initiala:", numere)
tree_sort(numere)
print("Lista sortata:", numere)