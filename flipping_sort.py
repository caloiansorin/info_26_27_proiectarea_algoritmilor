def flip(a, k):
    a[:k] = a[:k][::-1]


def flipping_sort(a):
    n = len(a)

    for i in range(n, 1, -1):
        maxim = a.index(max(a[:i]))

        if maxim != i - 1:
            flip(a, maxim + 1)
            flip(a, i)


a = [3, 1, 5, 2, 4]
flipping_sort(a)
print(a)