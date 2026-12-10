"""ข้อ 17 — social studies is 12% = 36 pupils, so Thai has 42 (14%); science is 100 − 35 − 15 − 12 − 6 − 14 = 18% = 54: 12 more.

The answer is the difference. ``check`` counts pupils."""

from fractions import Fraction

PARAMS = {'n': 300, 'maths': 35, 'eng': 15, 'soc': 12, 'other': 6, 'gap': 6}
ANSWER = 12
VARIANTS = [{'gap': 9}, {'maths': 30}, {'n': 200, 'gap': 4}]


def solve(n=300, maths=35, eng=15, soc=12, other=6, gap=6):
    soc = Fraction(n * soc, 100)
    thai = soc + gap
    sci = n - Fraction(n * (maths + eng + other), 100) - soc - thai
    v = sci - thai
    return int(v) if v.denominator == 1 else float(v)


def check(n=300, maths=35, eng=15, soc=12, other=6, gap=6):
    counts = {k: n * p / 100 for k, p in (("m", maths), ("e", eng), ("s", soc), ("o", other))}
    counts["t"] = counts["s"] + gap
    counts["sci"] = n - sum(counts.values())
    v = counts["sci"] - counts["t"]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
