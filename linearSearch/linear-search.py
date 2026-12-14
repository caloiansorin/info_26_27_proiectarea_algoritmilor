def cautare_secventiala(arr, tinta):
    for index in range(len(arr)):
        if arr[index] == tinta:
            return index
            
    return -1

date_intrare = input("Introdu numerele separate prin spatiu: ")
numere = [int(x) for x in date_intrare.split()]
valoare_cautata = int(input("Introdu numarul pe care vrei să il cauti: "))

pozitie = cautare_secventiala(numere, valoare_cautata)

if pozitie != -1:
    print(f"Elementul {valoare_cautata} a fost gasit la indexul {pozitie} (pozitia {pozitie + 1}).")
else:
    print(f"Elementul {valoare_cautata} nu exista in lista.")