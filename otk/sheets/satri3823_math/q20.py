"""ข้อ 20 — 48 swimmers are 20%, so there are 240 pupils; football's right angle is 25%: 60.

The answer is the football fans. ``check`` works in degrees."""

from fractions import Fraction

PARAMS = {'swim': 48, 'pct': 20, 'foot_deg': 90}
ANSWER = 60
VARIANTS = [{'swim': 60}, {'foot_deg': 72}, {'pct': 25}]


def solve(swim=48, pct=20, foot_deg=90):
    v = Fraction(swim * 100, pct) * Fraction(foot_deg, 360)
    return int(v) if v.denominator == 1 else float(v)


def check(swim=48, pct=20, foot_deg=90):
    n = next(n for n in range(1, 10 ** 4) if n * pct == swim * 100)
    return n * foot_deg // 360 if n * foot_deg % 360 == 0 else n * foot_deg / 360
