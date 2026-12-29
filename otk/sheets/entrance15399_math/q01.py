"""ข้อ 1 — In 1, y + 1 < x < −y² needs y² + y + 1 < 0, which never happens.

``check`` looks for points on a grid."""
PARAMS = {'k': 1}                               # x − y > k
ANSWER = '1'
VARIANTS = [{'k': 0}]


def solve(k=1):
    return '1' if 1 - 4 * k <= 0 else 'ไม่มี'


def check(k=1):
    G = [j / 8 for j in range(-48, 49)]
    sets = (lambda x, y: x - y > k and y * y + x < 0, lambda x, y: x % 1 == 0 == y % 1 and y == x + 2 and y == 2 - 3 * x,
            lambda x, y: x >= 0 and abs(x) < y < x ** 0.5, lambda x, y: -1 <= x < 4 and y == -2)
    return ', '.join(str(i) for i, s in enumerate(sets, 1) if not any(s(x, y) for x in G for y in G)) or 'ไม่มี'
