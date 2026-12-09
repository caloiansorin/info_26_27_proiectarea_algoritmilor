def _counting_sort_cifra(arr: list[int], exp: int) -> list[int]:
    """Sortează stabil elementele după cifra aflată la poziția exp (1, 10, 100...)."""
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    for val in arr:
        cifra = (val // exp) % 10
        count[cifra] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        cifra = (arr[i] // exp) % 10
        output[count[cifra] - 1] = arr[i]
        count[cifra] -= 1

    return output


def radix_sort(arr: list[int]) -> list[int]:
    """Sortează o listă de numere întregi nenegative folosind Radix Sort (LSD)."""
    if not arr:
        return []

    rezultat = arr[:]
    maxim = max(rezultat)
    exp = 1

    while maxim // exp > 0:
        rezultat = _counting_sort_cifra(rezultat, exp)
        exp *= 10

    return rezultat


# Exemplu de utilizare
date_radix = [170, 45, 75, 90, 802, 24, 2, 66]
print("Radix Sort:", radix_sort(date_radix))