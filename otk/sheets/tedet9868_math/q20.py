"""ข้อ 20 — The multiples of 28 from 112 to 980.

``check`` tests every number; m is the 7."""
PARAMS = {'m': 7}
ANSWER = 32
VARIANTS = [{'m': 5}]


def solve(m=7):
    return 999 // (4 * m) - 99 // (4 * m)


def check(m=7):
    return sum(n % 4 == 0 and n % m == 0 for n in range(100, 1000))

