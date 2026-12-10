"""ข้อ 11 — f − 5 = 4(s − 5) and f + s = 40 give s = 11 and f = 29 (option 3).

The answer is (father, child) for years ago y, ratio k and total T. ``check`` tries ages."""

from fractions import Fraction

PARAMS = {'y': 5, 'k': 4, 'T': 40}
ANSWER = (29, 11)
VARIANTS = [{'T': 50}, {'k': 3, 'T': 50}, {'y': 2, 'k': 5, 'T': 40}]


def solve(y=5, k=4, T=40):
    s = Fraction(T + (k - 1) * y, k + 1)
    f = T - s
    return (int(f), int(s)) if s.denominator == 1 else (float(f), float(s))


def check(y=5, k=4, T=40):
    for s in range(0, T + 1):
        f = T - s
        if f - y == k * (s - y):
            return (f, s)
    return None
