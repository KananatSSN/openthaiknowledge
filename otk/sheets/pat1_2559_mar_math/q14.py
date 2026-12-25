"""ข้อ 14 — the corners are (3, 3), (1, 9), (5, 11), (6, 2) with P = 6, −38, −20, 32. The greatest is at (6, 2), 36 + 4 = 40;
the difference is 70; (6, 2) and (1, 9) both lie on 7x + 5y = 52. All three hold.

The objective is px + qy and ``claims`` are 40, 70 and 52. ``check`` finds the corners from pairs of lines."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'p': 7, 'q': -5, 'claims': (40, 70, 52)}
ANSWER = 'กขค'
VARIANTS = [{'claims': (40, 60, 52)}, {'p': 1, 'q': 1}, {'p': -7, 'q': 5}, {'p': 1, 'q': -1, 'claims': (40, 12, 50)}]


def solve(p, q, claims):
    corners = ((3, 3), (1, 9), (5, 11), (6, 2))
    value = lambda c: p * c[0] + q * c[1]
    top, low = max(corners, key=value), min(corners, key=value)
    facts = (top[0] ** 2 + top[1] ** 2 == claims[0], value(top) - value(low) == claims[1],
             all(7 * x + 5 * y == claims[2] for x, y in (top, low)))
    return ''.join(n for n, t in zip('กขค', facts) if t) or 'ไม่มี'


def check(p, q, claims):
    rows = ((-1, -3, -12), (-3, -1, -12), (-1, 2, 17), (9, 1, 56))
    ranked = []
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        den = a * e - b * d
        x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
        if all(u * x + v * y <= w for u, v, w in rows):
            ranked.append((p * x + q * y, x, y))
    ranked.sort()
    (low, x0, y0), (top, x1, y1) = ranked[0], ranked[-1]
    facts = (x1 * x1 + y1 * y1 == claims[0], top - low == claims[1], 7 * x0 + 5 * y0 == claims[2] == 7 * x1 + 5 * y1)
    return ''.join(n for n, t in zip('กขค', facts) if t) or 'ไม่มี'
