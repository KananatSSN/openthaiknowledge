"""ข้อ 15 — a lap is ¾ of the big circle (693 m), half the small circle on OD (231 m) and OA (147 m): 1,071 m; 8.5 km is about 7.9
laps, nearest 8.

The answer is the nearest choice. ``check`` adds the arcs numerically and rescales π."""

from fractions import Fraction

PARAMS = {'r': 147, 'km': 8500, 'opts': (5, 8, 9, 12)}
ANSWER = 8
VARIANTS = [{'km': 10000}, {'r': 98}, {'km': 5000}]


def solve(r=147, km=8500, opts=(5, 8, 9, 12)):
    pi = Fraction(22, 7)
    lap = Fraction(3, 4) * 2 * pi * r + pi * Fraction(r, 2) + r
    v = km / lap
    return min(opts, key=lambda o: abs(o - v))


def check(r=147, km=8500, opts=(5, 8, 9, 12)):
    import math
    lap = 0.75 * 2 * math.pi * r + math.pi * r / 2 + r
    lap = r + (lap - r) * (22 / 7) / math.pi
    v = km / lap
    return min(opts, key=lambda o: abs(o - v))
