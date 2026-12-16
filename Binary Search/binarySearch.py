#Functioneaza pe o lista deja sortata. Cautarea incepe de la mijlocul listei, iar daca numarul din elementul mijlociu este mai mare sau mai mic decat tina,
#taie complet partea respectiva dimn sir, de ex: mai mare decat elementul mijlociu > taie prima jumatate, daca este mai mic decat elementul mijlociu > taie ultima jumatate
def cautare_binara(arr, tinta):
    stanga = 0
    dreapta = len(arr) - 1

    #Cat timp mai avem cel putin un element intre cei doi pereti
    while stanga <= dreapta:
        mijloc = (stanga + dreapta) // 2

        #Cazul 1: Am nimerit numarul cautat
        if arr[mijloc] == tinta:
            return mijloc

        #Cazul 2: Tinta e mai mare, mutam peretele stang dupa mijloc
        elif arr[mijloc] < tinta:
            stanga = mijloc + 1

        #Cazul 3: Tinta e mai mica, mutam peretele drept inainte de mijloc
        else:
            dreapta = mijloc - 1

    #Daca stanga a trecut peste dreapta, numarul nu exista in lista
    return -1

#Pentru testare, lista TREBUIE sa fie sortata!
numere = [4, 8, 15, 23, 42, 50, 99]
print(cautare_binara(numere, 42))  # Afiseaza: 4
print(cautare_binara(numere, 10))  # Afiseaza: -1