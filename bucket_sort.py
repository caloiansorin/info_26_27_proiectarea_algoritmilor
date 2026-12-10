def bucket_sort(a):
    if not a:
        return []

    n = max(a) // 10 + 1
    buckets = [[] for _ in range(n)]

    # Distribuim elementele
    for x in a:
        buckets[x // 10].append(x)

    # Sortam fiecare bucket si le unim
    rezultat = []

    for b in buckets:
        b.sort()
        rezultat.extend(b)

    return rezultat


a = [42, 15, 32, 7, 25, 12, 38, 4]
print(bucket_sort(a))