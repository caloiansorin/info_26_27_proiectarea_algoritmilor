lista = [1, 8, 3, 6, 9, 5, 7, 4]
dictionar = {}
for i in range(len(lista)):
    dictionar[lista[i]] = i

cautat = 6

if cautat in dictionar:
    print("element gasit pe pozitia", dictionar[cautat])
else:
    print("elementul nu a fost gasit")