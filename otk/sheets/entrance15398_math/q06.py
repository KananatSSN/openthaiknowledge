"""ข้อ 6 — √((−2)²) = 2, so an even root gives |a|.

``check`` tests rational numbers, decimals and roots."""
from fractions import Fraction as F

PARAMS = {'odd': False}                         # n = 3, 5, 7, … in statement 4
ANSWER = '4'
VARIANTS = [{'odd': True}]


def solve(odd=False):
    return 'ไม่มี' if odd else '4'


def check(odd=False):
    Q = {F(p, q) for q in range(1, 6) for p in range(-45, 46) if abs(F(p, q)) < 9}
    one = all((x - 9) / 2 < x and abs((x - 9) / 2) < 9 for x in Q)                 # a smaller one always exists
    two = all(F(a, 1) == a for a in range(-9, 10) if a)

    def repeating(block):                       # 0.(block) as a sum of a geometric series is rational
        x = F(int(block), 10 ** len(block) - 1)
        return x * 10 ** len(block) - x == int(block)
    three = all(repeating(b) for b in ('3', '09', '142857'))

    def root(t, n):
        return t ** (1 / n) if t >= 0 else -(-t) ** (1 / n)
    four = all(abs(root(a ** n, n) - a) < 1e-9 for a in (-3, -0.5, 0, 2) for n in ((3, 5, 7) if odd else (2, 4, 6)))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
