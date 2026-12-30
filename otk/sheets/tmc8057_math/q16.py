"""ข้อ 16 — 1 − x = 0 or |1 + x| = 1 with x ≤ 1: the solutions are 1, 0 and −2.

``check`` counts zeros on a net of eighths and sign changes between; c is the 1 inside the absolute value."""
PARAMS = {'c': 1}
ANSWER = 3
VARIANTS = [{'c': 2}]


def solve(c=1):
    if c == 1:
        return 3
    # c = 2: x² − x − 1 = 0 and x² + x − 3 = 0 with x ≤ 1
    r = [(1 - 5 ** 0.5) / 2, (1 + 5 ** 0.5) / 2, (-1 - 13 ** 0.5) / 2, (-1 + 13 ** 0.5) / 2]
    return sum(x <= 1 for x in r)


def check(c=1):
    v = [abs(c - (k / 8) ** 2) - 1 + k / 8 for k in range(-80, 81)]
    return sum(x == 0 for x in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
