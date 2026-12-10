"""ข้อ 10 — 600 ÷ 37.5 = 16 gaps with trees at both ends: 17 trees.

The answer is the trees. Lengths are in centimetres. ``check`` plants tree by tree."""

PARAMS = {'length': 60000, 'gap': 3750}
ANSWER = 17
VARIANTS = [{'gap': 2500}, {'length': 75000}, {'gap': 5000}]


def solve(length=60000, gap=3750):
    return length // gap + 1


def check(length=60000, gap=3750):
    n, x = 0, 0
    while x <= length:
        n += 1
        x += gap
    return n
