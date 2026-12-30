"""ข้อ 19 — 75 2/3 and 2 3/75 both have the sum 80.

``check`` builds the mixed numbers from the order of the digits; d lists the digits."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'d': (2, 3, 5, 7)}
ANSWER = 0
VARIANTS = [{'d': (2, 3, 5, 7, 8)}]


def solve(d=(2, 3, 5, 7)):
    best = []
    for p in permutations(d):
        for i in range(1, 3):
            for j in range(i + 1, i + 3):
                if 1 <= len(d) - j <= 2:
                    a, b, c = (int(''.join(map(str, t))) for t in (p[:i], p[i:j], p[j:]))
                    if b < c:
                        best.append((a + Fraction(b, c), a + b + c))
    return max(best)[1] - min(best)[1]


def check(d=(2, 3, 5, 7)):
    digits = sorted(str(x) for x in d)
    high = low = None
    for a in range(1, 100):
        for c in range(2, 100):
            for b in range(1, c):
                if len(str(a)) + len(str(b)) + len(str(c)) == len(digits) and sorted(f'{a}{b}{c}') == digits:
                    if high is None or (a, b * high[2]) > (high[0], high[1] * c):
                        high = (a, b, c)
                    if low is None or (a, b * low[2]) < (low[0], low[1] * c):
                        low = (a, b, c)
    return sum(high) - sum(low)

