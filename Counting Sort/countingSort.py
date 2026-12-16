#Asta e numarul pe care trebuie sa il sortam scris intr-un string
numar = "2332162617"
#arr este lista formata prin parcurgerea fiecarei cifra din numar(sir), pe care il transforma din string in numar intreg,deci numarul este transformat dintr-un string
#intr-un array format din numere intregi.
arr = [int(c) for c in numar] #[2,3,3,2,1,6,2,6,1,7]

#PASUL 1: Count - de cate ori apare fiecare cifra
count = [0] * 10 #count creaza o lista cu 10 zerouri([0,0,0,0...0,]) in care avem 10 pozitii (0-9).
#Pentru fiecare cifra x din numar(arr, cel transformat din string in lista cu nimere intregi), mergem la pozitia x din count si adaugam 1, adica de fiecare data cand
#intalneste aceiasi cifra adaugam 1 pe pozitia ei.
for x in arr:
    count[x] += 1
#Afisam lista care arata de cate ori a fost gasit fiecare numar.
print("Count :", count) # [0, 2, 3, 2, 0, 0, 2, 1, 0, 0]

#PASUL 2: Count2 - adunam fiecare pozitie cu cea de dinainte
#Pentru fiecare pozitie i din raza (1-10), adica cele 10 pozitie pe care le avem, luam pe rand din lista creata anterior fiecare pozitie pe rand si adunam numarul de pe
#pozitia respectiva cu numarul de pe pozitia anterioara, ceea ce v-a rezulta in cazul de fata count[0] = 0 adica 0=0+0, count[1] = 2 adica 2 = 2+0 count[2] = 3 adica 3 = 3+2,
#pana cand se terminal pozitiile.
for i in range(1, 10):
    count[i] = count[i] + count[i - 1]
#Afisam lista care arata pozitiile calculate
print("Count2:", count) # [0, 2, 5, 7, 7, 7, 9, 10, 10, 10]

#PASUL 3: Sort - punem fiecare cifra pe locul ei
#Se creaza o lista goala egala cu lungimea listei originale
sortat = [0] * len(arr)
#Luam pe rand fiecare cifra din numarul initial, ii calculam pozitia
for x in arr:
    poz = count[x] - 1  # scadem 1 pentru ca pozitiile incep de la 0
    sortat[poz] = x
    count[x] -= 1   # urmatorul x va merge un loc mai in stanga

#Afisam lista finala sortata
print("Sort  :", sortat)  # [1, 1, 2, 2, 2, 3, 3, 6, 6, 7]