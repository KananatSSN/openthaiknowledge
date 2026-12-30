"""ข้อ 16 — The sides are 8, 12 and 16. The answer is the option number.

``check`` searches the sides; p is the perimeter."""
from itertools import combinations

PARAMS = {'p': 36}
ANSWER = 1
VARIANTS = [{'p': 54}]


def solve(p=36):
    k = p // 9
    a, b, c = 2 * k, 3 * k, 4 * k
    good = [n for n, ok in enumerate((c == 16, a == 12, 20 in (b - a, c - b, c - a), 21 in (a + b, b + c, a + c)), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(p=36):
    s = next((a, b, p - a - b) for a in range(1, p) for b in range(a, p) if 3 * a == 2 * b and 4 * b == 3 * (p - a - b))
    pairs = list(combinations(s, 2))
    good = [n for n, ok in enumerate((max(s) == 16, min(s) == 12, any(y - x == 20 for x, y in pairs), any(x + y == 21 for x, y in pairs)), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)

