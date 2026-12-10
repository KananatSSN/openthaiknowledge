"""ข้อ 17 — ร้อยละ 17 is 0.17 (option 3).

The answer is p% as a decimal, p ÷ 100. ``check`` shifts the decimal point two places in the digit string."""

from fractions import Fraction

PARAMS = {'p': 17}
ANSWER = 0.17
VARIANTS = [{'p': 71}, {'p': 1.7}, {'p': 170}]


def solve(p=17):
    v = Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p=17):
    s = str(p)
    whole, _, frac = s.partition(".")
    digits = (whole.rjust(3, "0") + frac).lstrip("-")
    out = digits[:-2 - len(frac)] + "." + digits[-2 - len(frac):]
    return float(out)
