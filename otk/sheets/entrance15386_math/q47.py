"""ข้อ 47 — (x² + x + 1)/(x + 1) → 3/2, times 4.

``check`` takes a value close to 1."""
PARAMS = {'c': 3}
ANSWER = 6
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': -1}]


def solve(c=3):
    return (1 + c) * 3 / 2


def check(c=3):
    x = 1 + 1e-7
    return (1 + c) * (x * x * x - 1) / (x * x - 1)
