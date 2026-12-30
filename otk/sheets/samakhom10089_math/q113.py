"""ข้อ 113 — 1! + … + 6! = 873 leaves 33 and B = 1001! − 2 leaves 68: r₁ − r₂ = −35 is a multiple of 5.

``check`` adds the factorials modulo m; m is the divisor 70."""
PARAMS = {'m': 70}
ANSWER = '3'
VARIANTS = [{'m': 35}]


def solve(m=70):
    # every factorial from 7! on is a multiple of 70 and of 35
    a, b = (1 + 2 + 6 + 24 + 120 + 720) % m, m - 2
    good = (a > b, (a + b) % 7 == 0, (a - b) % 5 == 0, a * b % 17 != 0)
    return ', '.join(k for k, ok in zip('1234', good) if ok)


def check(m=70):
    f, a, b = 1, 1, 0
    for k in range(2, 1001):
        f = f * k % m
        a = (a + f) % m
        b = (b + k * f) % m
    good = (a > b, (a + b) % 7 == 0, (a - b) % 5 == 0, a * b % 17 != 0)
    return ', '.join(k for k, ok in zip('1234', good) if ok)
