"""ข้อ 4 — twelve deposits of 120 baht total 1,440 baht; with 4.5% of the total added, 1,440 × 1.045 = 1,504.8 baht (option 1).

The stem gives the interest as 4.5% "of all the deposits" and no deposit dates, so, like the printed key, the solver adds p% of the year's total. The answer is the balance after a year. ``check`` adds the deposits month by month, then the interest in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'monthly': 120, 'months': 12, 'p': 4.5}
ANSWER = 1504.8
VARIANTS = [{'monthly': 150}, {'p': 3.5}, {'monthly': 200, 'months': 10, 'p': 2.5}]


def solve(monthly=120, months=12, p=4.5):
    total = monthly * months
    v = total * (1 + Fraction(str(p)) / 100)
    return int(v) if v.denominator == 1 else float(v)


def check(monthly=120, months=12, p=4.5):
    total = 0
    for _ in range(months):
        total += monthly
    v = Fraction(total) + Fraction(total * round(p * 100), 10000)
    return int(v) if v.denominator == 1 else float(v)
