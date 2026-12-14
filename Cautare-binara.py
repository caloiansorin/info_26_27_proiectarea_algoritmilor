def cautare_binara(lista,valoare):
    stanga=0
    dreapta=len(lista)-1

    while stanga<=dreapta:
        mijloc=(stanga + dreapta) // 2

        if lista[mijloc] == valoare:
            return mijloc
        elif lista[mijloc] < valoare:
            stanga = mijloc + 1
        else:
            dreapta = mijloc - 1
    return -1

numere=[3,5,8,12,15,20]

valoare = int(input("Introdu numarul cautat: "))
pozitie = cautare_binara(numere,valoare)

if pozitie != -1:
    print("Numarul a fost gasit pe pozitia: ",pozitie)
else:
    print("Numarul nu a fost gasit.")