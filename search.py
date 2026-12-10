def sequential_search(values, target):
    """Return the first matching index, or -1 when target is absent."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values, target):
    """Search an ascending sequence; return a matching index or -1."""
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def dictionary_search(values, key):
    """Return the value for key, or None if the key is not present."""
    return values.get(key)


if __name__ == "__main__":
    numbers = [1, 3, 5, 7, 9]
    print("Sequential:", sequential_search(numbers, 5))
    print("Binary:", binary_search(numbers, 5))
    print("Dictionary:", dictionary_search({"ana": 10, "ion": 20}, "ana"))
