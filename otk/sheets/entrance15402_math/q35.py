"""ข้อ 35 — ln(xⁿ/eˣ) = x(n ln x/x − 1) goes to −∞, so the limit is 0.

``check`` works out the logarithm far out for several n."""
from math import log

PARAMS = {'turned': False}                      # xⁿ/eˣ, or eˣ/xⁿ
ANSWER = '3'
VARIANTS = [{'turned': True}]


def solve(turned=False):
    return '5' if turned else '3'


def check(turned=False):
    s = -1 if turned else 1
    v = [s * (n * log(x) - x) for n in (-2, 0, 1, 5, 40) for x in (1e4, 1e6)]
    return '3' if max(v) < -1000 else '5'
