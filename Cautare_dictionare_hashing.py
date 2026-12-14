studenti = {
    101: "Ana",
    102: "Maria",
    103: "Andrei",
    104: "Ion",
    105: "Elena"
}
cod = int(input("Introdu codul studentului cautat: "))

if cod in studenti:
    print("Studentul a fost gasit: ",studenti[cod])
else:
    print("Studentul nu a fost gasit.")