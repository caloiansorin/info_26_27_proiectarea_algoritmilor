def binary_search(a, x):
    st = 0
    dr = len(a) - 1

    while st <= dr:
        mij = (st + dr) // 2

        if a[mij] == x:
            return mij

        elif a[mij] < x:
            st = mij + 1

        else:
            dr = mij - 1

    return -1


a = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(a, 9))