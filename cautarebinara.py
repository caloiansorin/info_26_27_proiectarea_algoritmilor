def cautare_binara(lista, tinta):
    stanga = 0
    dreapta = len(lista) - 1

    while stanga <= dreapta:
        mijloc = (stanga + dreapta) // 2

        if lista[mijloc] == tinta:
            return mijloc 
        elif lista[mijloc] < tinta:
            stanga = mijloc + 1  
        else:
            dreapta = mijloc - 1  

    return -1 


numere = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
cautat = 23

pozitie = cautare_binara(numere, cautat)

if pozitie != -1:
    print(f"Elementul {cautat} a fost găsit la indexul {pozitie}.")
else:
    print(f"Elementul {cautat} nu se află în listă.")