"""ข้อ 3 — 360 seconds = 6 minutes (option 1).

The answer is the time in minutes. ``check`` counts off 60 seconds at a time."""

from fractions import Fraction

PARAMS = {'sec': 360}
ANSWER = 6
VARIANTS = [{'sec': 540}, {'sec': 90}, {'sec': 1200}]


def solve(sec=360):
    v = Fraction(sec, 60)
    return int(v) if v.denominator == 1 else float(v)


def check(sec=360):
    left, m = sec, 0
    while left >= 60:
        left -= 60
        m += 1
    return m if left == 0 else sec / 60
