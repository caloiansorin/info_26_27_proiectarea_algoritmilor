def heap_sort(values):
    """Return a sorted copy of comparable values using an in-place max heap."""
    result = values.copy()
    size = len(result)

    def sift_down(root: int, heap_size: int) -> None:
        while True:
            largest = root
            left = 2 * root + 1
            right = left + 1

            if left < heap_size and result[left] > result[largest]:
                largest = left
            if right < heap_size and result[right] > result[largest]:
                largest = right
            if largest == root:
                return

            result[root], result[largest] = result[largest], result[root]
            root = largest

    for root in range(size // 2 - 1, -1, -1):
        sift_down(root, size)

    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end)

    return result


if __name__ == "__main__":
    print(heap_sort([8, 3, 6, 2, 7, 1, 5]))
