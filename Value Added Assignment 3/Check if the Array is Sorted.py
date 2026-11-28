def isSorted(arr, n=None):
    if n is None:
        n = len(arr)

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True