"""ข้อ 10 — 3.14 · 1 · 4 · 12/6 = 25.12, about 25.

``check`` adds the thin strips of the cones; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 25
VARIANTS = [{'n': 24}]


def solve(n=12):
    return round(3.14 * 4 * n / 6)


def check(n=12):
    one = sum(2 * 3.14 / 360 * 4 / 2 for _ in range(360))
    return round(sum(one / 6 for _ in range(n)))

