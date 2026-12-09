class NodBST:
    def __init__(self, valoare):
        self.valoare = valoare
        self.stanga = None
        self.dreapta = None


def _insereaza(radacina: NodBST | None, valoare) -> NodBST:
    if radacina is None:
        return NodBST(valoare)
    if valoare < radacina.valoare:
        radacina.stanga = _insereaza(radacina.stanga, valoare)
    else:
        radacina.dreapta = _insereaza(radacina.dreapta, valoare)
    return radacina


def _parcurgere_inordine(radacina: NodBST | None, colector: list) -> None:
    if radacina is not None:
        _parcurgere_inordine(radacina.stanga, colector)
        colector.append(radacina.valoare)
        _parcurgere_inordine(radacina.dreapta, colector)


def tree_sort(arr: list) -> list:
    """Sortează o listă folosind un arbore binar de căutare (BST) și parcurgere inordine."""
    if not arr:
        return []

    radacina = None
    for valoare in arr:
        radacina = _insereaza(radacina, valoare)

    sortat: list = []
    _parcurgere_inordine(radacina, sortat)
    return sortat


# Exemplu de utilizare
date_tree = [50, 30, 70, 20, 40, 60, 80]
print("Tree Sort:", tree_sort(date_tree))