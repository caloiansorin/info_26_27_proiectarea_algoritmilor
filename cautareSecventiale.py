def cautare_secventiala(lista: list, tinta) -> int:
    """Returnează indexul elementului căutat sau -1 dacă nu există."""
    for index, valoare in enumerate(lista):
        if valoare == tinta:
            return index
    return -1


# Exemplu de utilizare
numere = [14, 3, 27, 8, 19, 42]
pozitie = cautare_secventiala(numere, 19)
print("Căutare secvențială - index:", pozitie)  # Output: 4