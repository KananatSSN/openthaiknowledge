"""ข้อ 14 — 15 − 12.

``check`` compares the ends of the strips; e is the right end 18 of A."""
PARAMS = {'e': 18}
ANSWER = 3
VARIANTS = [{'e': 20}]


def solve(e=18):
    return (e - 3) - (13 - 1)


def check(e=18):
    a, b = set(range(3, e)), set(range(1, 13))
    return len(a - b) - len(b - a)

