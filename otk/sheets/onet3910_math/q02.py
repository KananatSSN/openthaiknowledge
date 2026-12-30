"""ข้อ 2 — 3000 + 27000 · 20 = 543000.

``check`` adds twenty times; b is the 88000."""
PARAMS = {'b': 88000}
ANSWER = 543000
VARIANTS = [{'b': 98000}]


def solve(b=88000):
    return 3000 + (115000 - b) * 20


def check(b=88000):
    s = 3000
    for _ in range(20):
        s += 115000 - b
    return s

