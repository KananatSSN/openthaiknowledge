"""ข้อ 20 — 7 · 140, the middle day.

``check`` adds day by day; a is the 95 ml."""
PARAMS = {'a': 95}
ANSWER = 980
VARIANTS = [{'a': 90}]


def solve(a=95):
    return 7 * (a + 3 * 15)


def check(a=95):
    total = 0
    for _ in range(7):
        total += a
        a += 15
    return total

