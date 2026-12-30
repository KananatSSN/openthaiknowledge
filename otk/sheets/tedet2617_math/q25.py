"""ข้อ 25 — 5 + 4 + 3 + 2 + 1.

``check`` chooses the upper and lower edge; n is the 5 stripes."""
PARAMS = {'n': 5}
ANSWER = 15
VARIANTS = [{'n': 7}]


def solve(n=5):
    return n * (n + 1) // 2


def check(n=5):
    return sum(top < low for top in range(n + 1) for low in range(n + 1))

