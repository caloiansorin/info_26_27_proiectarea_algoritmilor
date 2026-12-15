lista = [1, 3, 4, 5, 6, 7, 8, 9]

cautat = 6
stanga = 0
dreapta = len(lista) - 1
gasit = False

while stanga <= dreapta:
    mijloc = (stanga + dreapta) // 2

    if lista[mijloc] == cautat:
        print("element gasit pe pozitia", mijloc)
        gasit = True
        break

    elif lista[mijloc] < cautat:
        stanga = mijloc + 1

    else:
        dreapta = mijloc - 1

if gasit == False:
    print("elementul nu a fost gasit")