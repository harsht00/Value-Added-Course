def lcm(n1, n2):
    a = n1
    b = n2

    while b != 0:
        a, b = b, a % b

    gcd = a
    return (n1 * n2) // gcd