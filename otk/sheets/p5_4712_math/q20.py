"""ข้อ 20 — ร้อยละ 108 is 1.08 (option 2).

The answer is p% as a decimal, p ÷ 100. ``check`` shifts the decimal point two places in the digit string."""

from fractions import Fraction

PARAMS = {'p': 108}
ANSWER = 1.08
VARIANTS = [{'p': 18}, {'p': 1008}, {'p': 10.8}]


def solve(p=108):
    v = Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p=108):
    s = str(p)
    whole, _, frac = s.partition(".")
    digits = (whole.rjust(3, "0") + frac).lstrip("-")
    out = digits[:-2 - len(frac)] + "." + digits[-2 - len(frac):]
    return float(out)
