def cautare_secventiala(lista, valoare):
    for i in range (len(lista)):
        if lista[i] == valoare:
            return i
    return -1

numere = [12,5,8,20,3,15]
valoare = int(input("Introdu numarul cautat: "))
pozitie = cautare_secventiala(numere,valoare)

if pozitie !=-1:
    print("Numarul a fost gasit pe pozitia: ",pozitie)
else:
    print("Numarul nu a fost gasit.")