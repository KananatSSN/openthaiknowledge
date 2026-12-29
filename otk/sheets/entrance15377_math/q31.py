"""ข้อ 31 — the class has 25 + 20 + 24 − 7 − 9 − 8 + 5 = 50 pupils, all in some subject; those without social studies are 50 − 24.

``check`` fills the seven regions one by one."""
from fractions import Fraction as F

PARAMS = {'e': 25, 'm': 20, 's': 24, 'em': 7, 'es': 9, 'ms': 8, 'all3': 5}
ANSWER = 0.52
VARIANTS = [{'em': 12}, {'s': 34}]


def solve(e=25, m=20, s=24, em=7, es=9, ms=8, all3=5):
    n = e + m + s - em - es - ms + all3
    return F(n - s, n)


def check(e=25, m=20, s=24, em=7, es=9, ms=8, all3=5):
    outside = [em - all3, e - em - es + all3, m - em - ms + all3]
    inside = [es - all3, ms - all3, all3, s - es - ms + all3]
    return F(sum(outside), sum(outside + inside))
