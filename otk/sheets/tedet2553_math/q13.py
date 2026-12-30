"""ข้อ 13 — 36 + 3 + 4.

``check`` rolls the dice; h is the upper bound 5."""
PARAMS = {'h': 5}
ANSWER = 43
VARIANTS = [{'h': 6}]


def solve(h=5):
    return 36 + sum(k - 1 for k in range(4, h + 1))


def check(h=5):
    rolls = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    return len(rolls) + sum(4 <= a + b <= h for a, b in rolls)

