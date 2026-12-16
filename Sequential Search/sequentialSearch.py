#Cel mai simplu mod de cautare, trece prin fiecare element din lista pe rand si il compara cu tinta pana o gaseste sau se termina elementele
def cautare_secventiala(arr, tinta):
    #Parcurgem lista pozitie cu pozitie, de la 0 la final
    for i in range(len(arr)):
        #Daca am gasit numarul cautat, returnam !POZITIA! lui
        if arr[i] == tinta:
            return i

    #Daca s-a terminat bucla si nu l-am gasit, returnam -1
    return -1

numere = [15, 8, 42, 4, 23]
print(cautare_secventiala(numere, 4))   # Afiseaza: 3
#Cazul in care nu se gaseste tinta
print(cautare_secventiala(numere, 99))  # Afiseaza: -1