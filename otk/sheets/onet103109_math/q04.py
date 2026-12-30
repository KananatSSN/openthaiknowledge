"""ข้อ 4 — The sides are 9, 12 and 15, and 12 + 15 = 27. The answer is the option number.

``check`` finds the sides by a search; p is the perimeter."""
from itertools import combinations

PARAMS = {'p': 36}
ANSWER = 4
VARIANTS = [{'p': 60}]


def solve(p=36):
    k = p // 12
    a, b, c = 3 * k, 4 * k, 5 * k
    good = [n for n, ok in enumerate((5 in (a, b, c), c == 16, 5 in (b - a, c - b, c - a), 27 in (a + b, b + c, a + c)), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(p=36):
    s = next((a, b, p - a - b) for a in range(1, p) for b in range(a, p) if 4 * a == 3 * b and 5 * b == 4 * (p - a - b))
    pairs = list(combinations(s, 2))
    good = [n for n, ok in enumerate((5 in s, max(s) == 16, any(y - x == 5 for x, y in pairs), any(x + y == 27 for x, y in pairs)), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)

