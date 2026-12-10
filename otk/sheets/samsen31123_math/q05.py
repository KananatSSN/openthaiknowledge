"""ข้อ 5 — the mean of 10 rose by 3.5, so the total rose by 35: the score was recorded 35 too low (option 2).

The answer is the option. ``check`` tries the wrong score."""

from fractions import Fraction

PARAMS = {'n': 10, 'm1': (57, 4), 'm2': (71, 4)}
ANSWER = 2
VARIANTS = [{'m2': (43, 4)}, {'n': 1}, {'m1': (71, 4), 'm2': (57, 4)}]


def solve(n=10, m1=(57, 4), m2=(71, 4)):
    d = (Fraction(*m2) - Fraction(*m1)) * n
    opts = [(-Fraction(7, 2)), Fraction(-35), Fraction(7, 2), Fraction(35)]      # recorded − true
    rec = -d
    return opts.index(rec) + 1 if rec in opts else None


def check(n=10, m1=(57, 4), m2=(71, 4)):
    true_total = Fraction(*m2) * n
    for k in range(-400, 401):
        wrong = Fraction(k, 2)
        if true_total + wrong == Fraction(*m1) * n:
            opts = [-3.5, -35, 3.5, 35]
            return opts.index(float(wrong)) + 1 if float(wrong) in opts else None
    return None
