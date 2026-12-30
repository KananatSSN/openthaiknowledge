"""ข้อ 15 — 60⁵ = 777 600 000 is a little larger and the units digit is 8: x = 58 with the digit sum 13.

``check`` takes out prime factors; n is the 656 356 768."""
PARAMS = {'n': 656356768}
ANSWER = 13
VARIANTS = [{'n': 39135393}]


def solve(n=656356768):
    x = 1
    while x ** 5 < n:
        x += 1
    assert x ** 5 == n
    return sum(map(int, str(x)))


def check(n=656356768):
    x, p = 1, 2
    while n > 1:
        while n % p == 0:
            n //= p ** 5
            x *= p
        p += 1
    return x // 10 + x % 10

