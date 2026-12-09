def cautare_binara(lista_sortata: list, tinta) -> int:
    """Returnează indexul elementului într-o listă sortată crescător sau -1."""
    stanga = 0
    dreapta = len(lista_sortata) - 1

    while stanga <= dreapta:
        mijloc = (stanga + dreapta) // 2
        valoare_mijloc = lista_sortata[mijloc]

        if valoare_mijloc == tinta:
            return mijloc
        elif valoare_mijloc < tinta:
            stanga = mijloc + 1
        else:
            dreapta = mijloc - 1

    return -1


# Exemplu de utilizare
numere_sortate = [3, 8, 14, 19, 27, 42]
pozitie = cautare_binara(numere_sortate, 27)
print("Căutare binară - index:", pozitie)  # Output: 4