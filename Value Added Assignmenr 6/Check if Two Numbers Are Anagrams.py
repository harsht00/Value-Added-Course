def anagram(n1: int, n2: int) -> bool:
    freq = [0] * 10

    if n1 == 0:
        freq[0] += 1

    if n2 == 0:
        freq[0] -= 1

    while n1 > 0:
        digit = n1 % 10
        freq[digit] += 1
        n1 //= 10

    while n2 > 0:
        digit = n2 % 10
        freq[digit] -= 1
        n2 //= 10

    for count in freq:
        if count != 0:
            return False

    return True