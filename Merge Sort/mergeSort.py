def merge_sort(arr):
    if len(arr) < 2:
        return arr

    mij = len(arr) // 2
    left = merge_sort(arr[:mij])
    right = merge_sort(arr[mij:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1

    while i < len(left):
        result.append(left[i])
        i = i + 1

    while j < len(right):
        result.append(right[j])
        j = j + 1

    return result

numere = [8, 3, 5, 1, 7, 2, 6, 4]
print(merge_sort(numere))