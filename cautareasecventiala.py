lista = [1, 8, 3, 6, 9, 5, 7, 4]

cautat = 6
n = len(lista)
gasit = False

for i in range(n):
    if lista[i] == cautat:
        print("element gasit pe pozitia", i)
        gasit = True
        break

if gasit == False:
    print("elementul nu a fost gasit")