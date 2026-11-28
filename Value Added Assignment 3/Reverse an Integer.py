def reverseNumber(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    return reverse * sign