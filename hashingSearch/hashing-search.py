def functie_hash(cheie, dimensiune_tabela):
    return abs(cheie) % dimensiune_tabela

def construieste_tabela_hash(arr):
    dimensiune = max(len(arr), 1)
    tabela = [[] for _ in range(dimensiune)]
    
    for index_original, numar in enumerate(arr):
        pozitie_hash = functie_hash(numar, dimensiune)
        tabela[pozitie_hash].append((numar, index_original))
        
    return tabela

def cautare_hash(tabela, tinta):
    dimensiune = len(tabela)
    pozitie_hash = functie_hash(tinta, dimensiune)
    
    for numar, index_original in tabela[pozitie_hash]:
        if numar == tinta:
            return index_original
            
    return -1

date_intrare = input("Introdu numerele separate prin spatiu: ")
numere = [int(x) for x in date_intrare.split()]

if not numere:
    print("Eroare: Lista este goala!")
else:
    tabela_hash = construieste_tabela_hash(numere)
    
    print("\nStructura interna a tabelei hash (index_hash: [(valoare, index_initial)]):")
    for i, galeata in enumerate(tabela_hash):
        print(f"  Slot {i}: {galeata}")
        
    valoare_cautata = int(input("\nIntrodu numarul pe care vrei sa il cauti: "))
    pozitie = cautare_hash(tabela_hash, valoare_cautata)
    
    if pozitie != -1:
        print(f"Elementul {valoare_cautata} a fost gasit! In lista initiala se afla la indexul {pozitie}.")
    else:
        print(f"Elementul {valoare_cautata} nu exista in lista.")