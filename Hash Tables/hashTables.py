#Cautare cu dulapul. Facem un dulap cu 5 sertare, ca sa gasim unde intra fiecare element, folosim restul impartirii cu 5 (%5)
def cautare_hash(arr, tinta):
    #Facem un dulap cu 5 sertare goale
    tabela = [[], [], [], [], []]

    #Punem fiecare numar din lista in sertarul lui
    for x in arr:
        sertar = x % 5
        tabela[sertar].append(x)

    #Calculam direct sertarul in care ar trebui sa fie numarul cautat
    sertar_tinta = tinta % 5

    #Verificam doar in acel sertar
    for x in tabela[sertar_tinta]:
        if x == tinta:
            #Returnam numarul sertarului unde a fost gasit
            return sertar_tinta

    #Daca nu e in acel sertar, nu exista nicaieri
    return -1

numere = [12, 7, 25, 19, 3]
print(cautare_hash(numere, 7))
#Cazul in care nu exista
print(cautare_hash(numere, 99))