"""ข้อ 9 — 8 + 10 − 4.

``check`` finds the signs that fit the three examples; p lists left, right and bottom."""
PARAMS = {'p': (8, 4, 10)}
ANSWER = 14
VARIANTS = [{'p': (8, 5, 10)}]


def solve(p=(8, 4, 10)):
    return p[0] + p[2] - p[1]


def check(p=(8, 4, 10)):
    known = (((3, 1, 6), 8), ((7, 2, 3), 8), ((5, 3, 9), 11))
    signs = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if all(a * x + b * y + c * z == v for (x, y, z), v in known)]
    return sum(s * v for s, v in zip(signs[0], p)) if len(signs) == 1 else None

