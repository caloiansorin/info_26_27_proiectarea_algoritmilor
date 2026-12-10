def _radix_sort_nonnegative(values):
    if not values:
        return []

    result = values.copy()
    exponent = 1
    largest = max(result)

    while largest // exponent > 0:
        output = [0] * len(result)
        counts = [0] * 10

        for value in result:
            digit = (value // exponent) % 10
            counts[digit] += 1

        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]

        for value in reversed(result):
            digit = (value // exponent) % 10
            counts[digit] -= 1
            output[counts[digit]] = value

        result = output
        exponent *= 10

    return result


def radix_sort(values):
    """Return a sorted copy of integers using least-significant-digit radix sort."""
    if any(not isinstance(value, int) for value in values):
        raise TypeError("radix_sort accepts only integers")

    negatives = [-value for value in values if value < 0]
    nonnegatives = [value for value in values if value >= 0]
    sorted_negatives = _radix_sort_nonnegative(negatives)
    sorted_nonnegatives = _radix_sort_nonnegative(nonnegatives)
    return (
        [-value for value in reversed(sorted_negatives)]
        + sorted_nonnegatives
    )


if __name__ == "__main__":
    print(radix_sort([170, -45, 75, -90, 802, 24, 2, 66]))
