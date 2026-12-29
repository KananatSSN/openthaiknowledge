"""ข้อ 16 — 16 = a · 2³ gives a = 2.

``check`` halves the value once for each step back to x = 0."""
PARAMS = {'x': 3, 'y': 16, 'base': 2}
ANSWER = 2
VARIANTS = [{'y': 40}, {'x': 2, 'y': 45, 'base': 3}]


def solve(x=3, y=16, base=2):
    return y / base ** x


def check(x=3, y=16, base=2):
    for _ in range(x):
        y = y / base
    return y
