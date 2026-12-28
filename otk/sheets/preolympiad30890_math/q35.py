"""ข้อ 35 — 6 × 13 = 78 with sides 7 apart, so the perimeter is 38 m.

``check`` tries whole widths."""
import math

PARAMS = {'gap': 7, 'area': 78}
ANSWER = 38
VARIANTS = [{'area': 120}, {'gap': 4, 'area': 45}, {'gap': 10, 'area': 24}]


def solve(gap=7, area=78):
    return 2 * math.sqrt(gap * gap + 4 * area)   # w + l = √((l − w)² + 4wl)


def check(gap=7, area=78):
    return next(2 * (w + w + gap) for w in range(1, area) if w * (w + gap) == area)
