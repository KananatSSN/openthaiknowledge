"""ข้อ 35 — (x + 1)³ + 8 = 7 gives x = −2, and f(−2) = −1.

``check`` solves g(x) = 7 by halving."""
PARAMS = {'y': 7}
ANSWER = -1
VARIANTS = [{'y': 9}, {'y': 16}]


def solve(y=7):
    x = round(abs(y - 8) ** (1 / 3)) * (1 if y > 8 else -1) - 1
    return (x + 1) ** 2 - 2


def check(y=7):
    lo, hi = -50.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ((m + 3) * m + 3) * m + 9 < y else (lo, m)
    return lo * lo + 2 * lo - 1
