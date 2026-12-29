"""ข้อ 22 — No reaction or one: q⁵⁰⁰ + 500(0.0002)q⁴⁹⁹ = (0.9998 + 0.1)q⁴⁹⁹ = 1.0998(0.9998)⁴⁹⁹.

``check`` adds one person at a time."""

PARAMS = {'n': 500, 'p': 0.0002}
ANSWER = 1.0998 * 0.9998 ** 499
VARIANTS = [{'n': 200}, {'p': 0.001}, {'n': 50, 'p': 0.02}]


def solve(n=500, p=0.0002):
    return (1 - p + n * p) * (1 - p) ** (n - 1)


def check(n=500, p=0.0002):
    none, one = 1.0, 0.0
    for _ in range(n):
        none, one = none * (1 - p), one * (1 - p) + none * p
    return none + one
