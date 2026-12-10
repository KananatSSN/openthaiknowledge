"""ข้อ 24 — 80t + 90(t − 1/3) = 310 gives t = 2 hours after 06:45: they pass at 08:45.

The answer is the time in minutes after midnight. ``check`` steps minute by minute."""

from fractions import Fraction

PARAMS = {'d': 310, 'va': 80, 'vb': 90, 'start': 405, 'lag': 20}
ANSWER = 525
VARIANTS = [{'lag': 40}, {'d': 360}, {'va': 70, 'vb': 100}]


def solve(d=310, va=80, vb=90, start=405, lag=20):
    t = (Fraction(d) + Fraction(vb * lag, 60)) / (va + vb)
    v = start + t * 60
    return int(v) if v.denominator == 1 else float(v)


def check(d=310, va=80, vb=90, start=405, lag=20):
    m = 0
    while va * m / 60 + vb * max(0, m - lag) / 60 < d - 1e-9:
        m += 1
    exact = va * m / 60 + vb * max(0, m - lag) / 60
    if abs(exact - d) < 1e-9:
        return start + m
    t = (d + vb * lag / 60) / (va + vb)
    return start + t * 60
