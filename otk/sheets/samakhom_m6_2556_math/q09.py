"""ข้อ 9 — the key reads Y = a + bX as a fitted line; then the correlation, and with it X, is not fixed: choice 4.

``exact`` says whether all points lie on the line (then b = −1, a = 5 and X = 3, choice 3); ``y`` and ``total`` are the 2 and 5. The
answer lists the choice. ``check`` fits lines to data with equal variances."""
from fractions import Fraction

PARAMS = {'exact': False, 'y': 2, 'total': 5}
ANSWER = (4,)
VARIANTS = [{'exact': True}, {'exact': True, 'y': 7}, {'exact': True, 'y': 8}]


def solve(exact, y, total):
    if not exact:
        return (4,)
    return tuple(i for i, v in enumerate((-2, -3, 3), 1) if v == total - y)


def check(exact, y, total):
    seen = set()
    for m in (0, 1, 4):
        U = (-3, -1, 1, 3)
        for V in ((3, 1, -1, -3), (1, 3, -1, -3), (3, -1, 1, -3)):
            if exact and any(u + v for u, v in zip(U, V)):
                continue
            X, Y = [m + u for u in U], [total - m + v for v in V]
            b = Fraction(sum(u * v for u, v in zip(U, V)), sum(u * u for u in U))
            assert b < 0
            seen.add(sum(X) / Fraction(4) + (y - sum(Y) / Fraction(4)) / b)
    if len(seen) > 1:
        return (4,)
    return tuple(i for i, v in enumerate((-2, -3, 3), 1) if v == list(seen)[0])
