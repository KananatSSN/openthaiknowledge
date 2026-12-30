"""ข้อ 26 — 14² + 48² = 50², so ABC is right-angled with the area 336; ACD has half of it: 336 + 168 = 504.

``check`` uses coordinates; cd is the 25."""
from math import sqrt

PARAMS = {'cd': 25}
ANSWER = 504
TOL = 1e-9
VARIANTS = [{'cd': 20}]


def solve(cd=25):
    s = (50 + 14 + 48) / 2
    whole = sqrt(s * (s - 50) * (s - 14) * (s - 48))
    return whole * (1 + cd / 50)


def check(cd=25):
    x = (48 ** 2 - 14 ** 2 + 50 ** 2) / 100                     # C over AB
    y = sqrt(48 ** 2 - x * x)
    pts = [(0, 0), (50, 0), (x, y), (x - cd, y)]
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2

