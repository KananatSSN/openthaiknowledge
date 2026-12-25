"""ข้อ 21 — median and mode 6 force x₂ = x₃ = 6; x₁ + x₄ = 16 and x₄ − x₁ = 9 give 3.5 and 12.5. With positions
r(n + 1)/4, Q₁ = 4.125 and Q₃ = 10.875, so the coefficient is 6.75/15 = 9/20.

``check`` searches every four-number list on a grid of quarters that meets the conditions."""
from collections import Counter
from fractions import Fraction

PARAMS = {'mean': 7, 'spread': 9, 'mid': 6}
ANSWER = Fraction(9, 20)
VARIANTS = [{'spread': 11}, {'mean': 9, 'spread': 10, 'mid': 8}, {'mean': 8, 'spread': 12}]


def solve(mean, spread, mid):
    ends = 4 * mean - 2 * mid
    x1, x4 = Fraction(ends - spread, 2), Fraction(ends + spread, 2)
    q1, q3 = x1 + (mid - x1) / 4, mid + 3 * (x4 - mid) / 4
    return (q3 - q1) / (q3 + q1)


def check(mean, spread, mid):
    found = set()
    for a in range(1, 4 * mean + 1):
        x1 = Fraction(a, 4)
        x4 = x1 + spread
        for b in range(a, 4 * mid + 1):
            x2 = Fraction(b, 4)
            x3 = 2 * mid - x2
            if not x2 <= x3 <= x4 or x1 + x2 + x3 + x4 != 4 * mean:
                continue
            top = Counter((x1, x2, x3, x4)).most_common()
            if top[0][0] == mid and top[0][1] > 1 and (len(top) == 1 or top[1][1] < top[0][1]):
                data = (x1, x2, x3, x4)
                at = lambda pos: data[int(pos) - 1] + (pos - int(pos)) * (data[int(pos)] - data[int(pos) - 1])
                q1, q3 = at(Fraction(5, 4)), at(Fraction(15, 4))
                found.add((q3 - q1) / (q3 + q1))
    return found.pop() if len(found) == 1 else None
