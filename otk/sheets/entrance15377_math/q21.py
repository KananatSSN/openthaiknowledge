"""ข้อ 21 — k = √5, the foci of H are (0, ±3): a² + b² = 9 and a²b² = 20 with a > b give a² = 5, b² = 4.

``check`` tries whole a² and b²."""
from math import sqrt

PARAMS = {'p': 4, 'q': 9, 'm': 2}
ANSWER = '5, 4'
VARIANTS = [{'q': 13}, {'p': 9, 'q': 25, 'm': 3}]


def solve(p=4, q=9, m=2):
    d = sqrt(q * q - 4 * m * m * (q - p))
    return f'{(q + d) / 2:g}, {(q - d) / 2:g}'


def check(p=4, q=9, m=2):
    k = sqrt(q - p)
    return next(f'{s}, {q - s}' for s in range(q) if 2 * s > q and abs(sqrt(s) * sqrt(q - s) - m * k) < 1e-9)
