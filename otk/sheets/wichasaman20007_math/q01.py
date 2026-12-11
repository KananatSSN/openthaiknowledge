"""ข้อ 1 — critical points −1, −1/2, 0, 3: the quotient is ≤ 0 on [−1, −1/2) ∪ (0, 3]. Its integers are −1, 1, 2, 3 —
four of them.

(x − p)(x − q)/((x − s)(x − t)) ≤ 0 (the 2 in 2x + 1 is a positive factor and changes nothing). ``solve`` reads the sign
from how many critical points lie to the right; ``check`` evaluates the quotient at every integer in a wide window."""
from fractions import Fraction as F

PARAMS = {'num': (-1, 3), 'den': (0, F(-1, 2))}
ANSWER = 4
VARIANTS = [{'num': (-2, 4)}, {'num': (1, 5), 'den': (2, 3)}, {'num': (-5, 1), 'den': (F(1, 2), 4)}]


def solve(num=(-1, 3), den=(0, F(-1, 2))):
    crit = sorted(list(num) + list(den))
    lo, hi = int(min(crit)) - 1, int(max(crit)) + 1
    count = 0
    for x in range(lo, hi + 1):
        if x in den:
            continue
        if x in num or sum(1 for c in crit if c > x) % 2 == 1:
            count += 1
    return count


def check(num=(-1, 3), den=(0, F(-1, 2))):
    count = 0
    for x in range(-1000, 1001):
        d = (x - den[0]) * (x - den[1])
        if d != 0 and F((x - num[0]) * (x - num[1])) / d <= 0:
            count += 1
    return count
