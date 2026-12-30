"""ข้อ 14 — For n = 1 the x³ terms cancel and only five terms are left; n = −1 gives 3x⁵ + x⁴ − 7x³ + 2x² + 3x − 3 with six terms.

``check`` puts the polynomials together for every n; terms is the 6."""
PARAMS = {'terms': 6}
ANSWER = (-1,)
VARIANTS = [{'terms': 5}]


def solve(terms=6):
    # the degree 5 comes from x^(n + 4) (n = 1) or 3x^(4 − n) (n = −1)
    found = []
    for n in (-1, 1):
        powers = {5: n - 3 if n == 1 else 3, 4: 1, 3: -3 + (3 if n == 1 else n - 3), 2: -2 * n, 1: 3, 0: -3}
        if sum(v != 0 for v in powers.values()) == terms:
            found.append(n)
    return tuple(found)


def check(terms=6):
    found = []
    for n in range(-4, 5):
        c = {}
        for power, k in ((n + 4, n), (4 - n, 3), (3, -2), (1, 4), (0, -5), (n + 4, -3), (4, 1), (3, -1), (2, -2 * n), (1, -1), (0, 2)):
            c[power] = c.get(power, 0) + k
        c = {p: k for p, k in c.items() if k}
        if max(c) == 5 and len(c) == terms:
            found.append(n)
    return tuple(found)

