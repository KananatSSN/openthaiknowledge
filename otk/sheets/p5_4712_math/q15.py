"""ข้อ 15 — ร้อยละ 26 is 0.26 (option 2).

The answer is p% as a decimal, p ÷ 100. ``check`` shifts the decimal point two places in the digit string."""

from fractions import Fraction

PARAMS = {'p': 26}
ANSWER = 0.26
VARIANTS = [{'p': 62}, {'p': 6}, {'p': 260}]


def solve(p=26):
    v = Fraction(str(p)) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p=26):
    s = str(p)
    whole, _, frac = s.partition(".")
    digits = (whole.rjust(3, "0") + frac).lstrip("-")
    out = digits[:-2 - len(frac)] + "." + digits[-2 - len(frac):]
    return float(out)
