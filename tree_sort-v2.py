class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def inorder(root, res):
    if root is not None:
        inorder(root.left, res)
        res.append(root.key)
        inorder(root.right, res)


def tree_sort(arr):
    if len(arr) == 0:
        return arr

    root = None
    for item in arr:
        root = insert(root, item)

    res = []
    inorder(root, res)
    return res


if __name__ == "__main__":
    data = list(map(int, input("Introdu numerele intregi separate prin spatiu: ").split()))
    print(tree_sort(data))
