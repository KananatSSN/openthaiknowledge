"""ข้อ 1 — 180 = 2² · 3² · 5.

``check`` compares all products of powers; n is the 180."""
PARAMS = {'n': 180}
ANSWER = 2
VARIANTS = [{'n': 540}]


def solve(n=180):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def check(n=180):
    return next(b for a in range(9) for b in range(9) for c in range(9) if 2 ** a * 3 ** b * 5 ** c == n)

