"""ข้อ 18 — 5% is 0.05 (option 2).

The answer is p% as a decimal, p ÷ 100. ``check`` shifts the decimal point two places in the digit string."""

from fractions import Fraction

PARAMS = {'p': 5}
ANSWER = 0.05
VARIANTS = [{'p': 50}, {'p': 0.5}, {'p': 15}]


def solve(p=5):
    v = Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p=5):
    s = str(p)
    whole, _, frac = s.partition(".")
    digits = (whole.rjust(3, "0") + frac).lstrip("-")
    out = digits[:-2 - len(frac)] + "." + digits[-2 - len(frac):]
    return float(out)
