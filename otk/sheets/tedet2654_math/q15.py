"""ข้อ 15 — 21 + 28 + 36.

``check`` tests all numbers; h is the 7 hundreds."""
PARAMS = {'h': 7}
ANSWER = 85
VARIANTS = [{'h': 8}]


def solve(h=7):
    return sum(a * (a - 1) // 2 for a in range(h, 10))


def check(h=7):
    return sum(str(v)[0] > str(v)[1] > str(v)[2] for v in range(100 * h + 1, 1000))

