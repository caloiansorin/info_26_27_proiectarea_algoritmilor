def bucket_sort(values):
    """Return a sorted copy of numeric values using bucket sort."""
    if not values:
        return []

    minimum = min(values)
    maximum = max(values)
    if minimum == maximum:
        return values.copy()

    buckets = [[] for _ in values]
    span = maximum - minimum

    for value in values:
        index = int((value - minimum) * len(buckets) // span)
        buckets[min(index, len(buckets) - 1)].append(value)

    result = []
    for bucket in buckets:
        bucket.sort()
        result.extend(bucket)

    return result


if __name__ == "__main__":
    print(bucket_sort([4.2, -1.5, 3.0, 4.2, 0.7]))
