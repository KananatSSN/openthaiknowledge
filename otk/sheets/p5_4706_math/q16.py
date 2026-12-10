"""ข้อ 16 — 5 laps of 750 m = 3,750 m = 3.75 km (option 1).

The answer is the distance in kilometres. ``check`` adds the laps in metres and splits the total."""

from fractions import Fraction

PARAMS = {'laps': 5, 'lap_m': 750}
ANSWER = 3.75
VARIANTS = [{'laps': 8}, {'lap_m': 600}, {'laps': 3, 'lap_m': 1250}]


def solve(laps=5, lap_m=750):
    v = Fraction(laps * lap_m, 1000)
    return int(v) if v.denominator == 1 else float(v)


def check(laps=5, lap_m=750):
    m = 0
    for _ in range(laps):
        m += lap_m
    km, r = divmod(m, 1000)
    return km + r / 1000
