"""ข้อ 14 — 200 − 7 · 15 = 95, and even places are hexagons. The answer is the pair (corners, number).

``check`` writes the pattern; n is the 8."""
PARAMS = {'n': 8}
ANSWER = (6, 95)
VARIANTS = [{'n': 11}]


def solve(n=8):
    return (6 if n % 2 == 0 else 4, 215 - 15 * n)


def check(n=8):
    a, corners = 200, 4
    for _ in range(n - 1):
        a, corners = a - 15, 10 - corners
    return (corners, a)

