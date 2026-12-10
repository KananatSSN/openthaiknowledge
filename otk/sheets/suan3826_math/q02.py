"""ข้อ 2 — the count leaves 4 when divided by 10, 9 and 8 and is at most 400: 360 + 4 = 364.

The answer is the durians. ``check`` tries every load."""

PARAMS = {'m': (10, 9, 8), 'r': 4, 'cap': 400}
ANSWER = 364
VARIANTS = [{'r': 7}, {'m': (10, 9, 6)}, {'m': (6, 5, 4), 'r': 3, 'cap': 100}]


def solve(m=(10, 9, 8), r=4, cap=400):
    import math
    L = math.lcm(*m)
    return max(k for k in range(r, cap + 1, L) if k > max(m))


def check(m=(10, 9, 8), r=4, cap=400):
    return max(n for n in range(1, cap + 1) if all(n % x == r for x in m) and n > max(m))
