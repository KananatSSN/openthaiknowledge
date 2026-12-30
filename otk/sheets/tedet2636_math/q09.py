"""ข้อ 9 — Only 91 and 74 are larger than 60.

``check`` compares without computing the results; b is the 60."""
PARAMS = {'b': 60}
ANSWER = 2
VARIANTS = [{'b': 40}]


def solve(b=60):
    return sum(v > b for v in (27 + 64, 72 - 46, 57 - 28, 77 - 58, 38 + 36, 32 + 14))


def check(b=60):
    rows = ((27, 64), (72, -46), (57, -28), (77, -58), (38, 36), (32, 14))
    return len([1 for p, r in rows if p > b - r])

