def cautare_secventiala(sir, element):
    for x in range(len(sir)):
        if sir[x] == element:
            print(f"Elementul {element} este pe pozitia {x}")

sir = [3, 15, 76, 20, 6, 31, 0]
element = 20
cautare_secventiala(sir, element)
