"""ข้อ 3 — (1, 4) → (1, −4) → (4, −2). The answer is the option number.

``check`` works backwards from each option; p is the point."""
PARAMS = {'p': (1, 4)}
ANSWER = 4
VARIANTS = [{'p': (-5, -4)}]


def solve(p=(1, 4)):
    x, y = p[0] + 3, -p[1] + 2
    return ((2, 6), (2, -4), (-2, 6), (4, -2), (6, 2)).index((x, y)) + 1


def check(p=(1, 4)):
    for k, (x, y) in enumerate(((2, 6), (2, -4), (-2, 6), (4, -2), (6, 2)), 1):
        if (x - 3, 2 - y) == p:
            return k
    return None

