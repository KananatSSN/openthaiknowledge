"""ข้อ 13 — Thai takes 100 − 40 − 20 − 5 − 20 = 15%; 600 is 40%, so 1,500 pupils and 225 like Thai.

The answer is the Thai fans. ``check`` counts pupils."""

from fractions import Fraction

PARAMS = {'pct': (40, 20, 5, 20), 'maths': 600}
ANSWER = 225
VARIANTS = [{'maths': 800}, {'pct': (40, 20, 10, 20)}, {'pct': (30, 20, 5, 20), 'maths': 450}]


def solve(pct=(40, 20, 5, 20), maths=600):
    n = Fraction(maths * 100, pct[0])
    v = n * (100 - sum(pct)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(pct=(40, 20, 5, 20), maths=600):
    n = next(n for n in range(1, 10 ** 5) if n * pct[0] == maths * 100)
    return n - sum(n * p // 100 for p in pct)
