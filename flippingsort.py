def flip_prefix(values, last_index):
    """Reverse values from index 0 through last_index."""
    left = 0
    right = last_index

    while left < right:
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1


def flipping_sort(values):
    """Sort a list in ascending order using prefix flips."""
    last_index = len(values) - 1

    while last_index > 0:
        largest_index = 0

        for index in range(1, last_index + 1):
            if values[index] > values[largest_index]:
                largest_index = index

        if largest_index != last_index:
            if largest_index != 0:
                flip_prefix(values, largest_index)
            flip_prefix(values, last_index)

        last_index -= 1

    return values


if __name__ == "__main__":
    numbers = [8, 3, 6, 2, 7, 1, 5]
    print(flipping_sort(numbers))