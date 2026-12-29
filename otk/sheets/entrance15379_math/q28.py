"""ข้อ 28 — g′(1) = 6 − f(1) − f′(1) = 5 gives f(1) = −1; f(9) − f(1) = 4 + 8.

``check`` adds f′ up in thin strips."""
PARAMS = {'slope': 5, 'at': 9}
ANSWER = 11
TOL = 1e-6
VARIANTS = [{'at': 4}, {'slope': 2}]


def solve(slope=5, at=9):
    f1 = 6 - 2 - slope
    return f1 + 2 * (at ** 0.5 - 1) + at - 1


def check(slope=5, at=9):
    n = 20000
    w = (at - 1) / n
    rise = sum((1 + (i + 0.5) * w) ** -0.5 + 1 for i in range(n)) * w
    return 6 - slope - 2 + rise
