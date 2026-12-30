"""ข้อ 14 — 3 + 6 + 1 + 5 + 7.

``check`` takes the white places from 45; b is the second picture."""
PARAMS = {'b': (1, 5, 7)}
ANSWER = 22
VARIANTS = [{'b': (1, 5, 8)}]


def solve(b=(1, 5, 7)):
    return sum({3, 6} | set(b))


def check(b=(1, 5, 7)):
    return 45 - sum(v for v in range(1, 10) if v not in (3, 6) and v not in b)

