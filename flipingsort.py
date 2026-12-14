def FLIP(v, k):
    stanga = 0
    dreapta = k
    while stanga < dreapta:
        v[stanga], v[dreapta] = v[dreapta], v[stanga]
        stanga = stanga + 1
        dreapta = dreapta - 1


def flipsort(v):
    n = len(v)

    for i in range(n, 1, -1):
        max_idx = 0
        for j in range(1, i):
            if v[j] > v[max_idx]:
                max_idx = j

        if max_idx != i - 1:
            if max_idx != 0:
                FLIP(v, max_idx)
            FLIP(v, i - 1)


vector = [23, 10, 20, 11, 12, 6, 7]
flipsort(vector)
print(vector)