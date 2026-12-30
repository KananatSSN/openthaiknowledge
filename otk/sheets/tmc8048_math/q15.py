"""ข้อ 15 — 150 km are left: 150/v − 150/(v + 15) = 1/2 gives v = 60, so the new speed is 75 km/h.

``check`` tests whole speeds; stop is the stop in minutes."""
from fractions import Fraction

PARAMS = {'stop': 30}
ANSWER = 75
VARIANTS = [{'stop': 50}]


def solve(stop=30):
    # v(v + 15) = 150 · 15 · 60/stop
    return round((15 + (225 + 4 * 135000 / stop) ** 0.5) / 2, 9)


def check(stop=30):
    whole = 450 / 0.75
    found = [v + 15 for v in range(1, 400) if Fraction(450, v) + Fraction(stop, 60) + Fraction(int(whole) - 450, v + 15) == Fraction(int(whole), v)]
    assert len(found) == 1
    return found[0]
