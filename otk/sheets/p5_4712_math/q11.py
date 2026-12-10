"""ข้อ 11 — ร้อยละ 90 is 0.9 (option 4).

The answer is p% as a decimal, p ÷ 100. ``check`` shifts the decimal point two places in the digit string."""

from fractions import Fraction

PARAMS = {'p': 90}
ANSWER = 0.9
VARIANTS = [{'p': 45}, {'p': 7}, {'p': 125}]


def solve(p=90):
    v = Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p=90):
    s = str(p)
    whole, _, frac = s.partition(".")
    digits = (whole.rjust(3, "0") + frac).lstrip("-")
    out = digits[:-2 - len(frac)] + "." + digits[-2 - len(frac):]
    return float(out)
