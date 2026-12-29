"""ข้อ 25 — a triangle with base 4 and height 6.

``check`` adds strips, exact for a line."""
PARAMS = {'p': (3, 6)}
ANSWER = 12
VARIANTS = [{'p': (3, 5)}, {'p': (5, 6)}]


def solve(p=(3, 6)):
    return (p[0] + 1) * p[1] / 2


def check(p=(3, 6)):
    n, w = 64, (p[0] + 1) / 64
    return round(sum(p[1] / (p[0] + 1) * (i + 0.5) * w for i in range(n)) * w, 9)
