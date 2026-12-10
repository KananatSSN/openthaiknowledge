"""ข้อ 11 — 85 km at 500 m a minute take (85 × 1,000) ÷ 500 = 170 minutes (option 4). The answer is the value of that number sentence. ``check`` rides minute by minute."""

from fractions import Fraction

PARAMS = {'km': 85, 'm_per_min': 500}
ANSWER = 170
VARIANTS = [{'km': 60}, {'m_per_min': 250}, {'km': 12, 'm_per_min': 400}]


def solve(km=85, m_per_min=500):
    v = Fraction(km * 1000, m_per_min)
    return int(v) if v.denominator == 1 else float(v)


def check(km=85, m_per_min=500):
    d, t = 0, 0
    while d < km * 1000:
        d += m_per_min
        t += 1
    return t if d == km * 1000 else km * 1000 / m_per_min
