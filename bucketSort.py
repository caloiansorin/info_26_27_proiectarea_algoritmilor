def bucket_sort(arr: list[float]) -> list[float]:
    """Sortează o listă de numere din intervalul [0, 1) folosind Bucket Sort."""
    n = len(arr)
    if n <= 1:
        return arr[:]

    buckets: list[list[float]] = [[] for _ in range(n)]

    for val in arr:
        idx = min(int(val * n), n - 1)
        buckets[idx].append(val)

    rezultat: list[float] = []
    for bucket in buckets:
        bucket.sort()
        rezultat.extend(bucket)

    return rezultat


# Exemplu de utilizare
date_bucket = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68]
print("Bucket Sort:", bucket_sort(date_bucket))