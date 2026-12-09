def cautare_in_dictionar(dictionar: dict, cheie):
    """Returnează valoarea asociată cheii sau None dacă cheia nu există."""
    return dictionar.get(cheie, None)


# Exemplu de utilizare: mapăm valoare -> index (sau orice altă informație)
index_dupa_valoare = {valoare: idx for idx, valoare in enumerate([14, 3, 27, 8, 19, 42])}

rezultat = cautare_in_dictionar(index_dupa_valoare, 42)
print("Căutare în dicționar - index:", rezultat)  # Output: 5

# Verificare rapidă a existenței unei chei
print("Există 100?", 100 in index_dupa_valoare)  # Output: False