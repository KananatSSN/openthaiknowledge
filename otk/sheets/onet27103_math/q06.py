"""ข้อ 6 — Two hours free, then 10 baht for each started hour up to 5 hours, then a flat 60: building D.

``steps`` are the fares after 1, 1.5, 2, … hours read off the graph. Each building is (rounds up, free hours, hours at
10 baht, later fare, flat). The answer lists the buildings that fit. ``check`` compares the jumps of the graph."""
import math

BUILDINGS = {'A': (True, 2, 5, 60, True), 'B': (False, 2, 3, 60, True), 'C': (True, 2, 3, 60, False),
             'D': (True, 2, 3, 60, True), 'E': (True, 2, 99, 0, False)}
TIMES = (1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7.5, 9, 10.5)
PARAMS = {'steps': (0, 0, 0, 10, 10, 20, 20, 30, 30, 60, 60, 60, 60, 60)}
ANSWER = 'D'
VARIANTS = [{'steps': (0, 0, 0, 10, 10, 20, 20, 30, 30, 40, 40, 60, 60, 60)},
            {'steps': (0, 0, 0, 10, 10, 20, 20, 30, 30, 40, 40, 60, 70, 90)},
            {'steps': (0, 0, 0, 0, 10, 10, 20, 20, 30, 30, 60, 60, 60, 60)}]


def fare(rule, t):
    up, free, middle, later, flat = rule
    h = math.ceil(t) if up else math.floor(t)
    if h <= free:
        return 0
    if h <= free + middle:
        return 10 * (h - free)
    return later if flat else 10 * middle + later * (h - free - middle)


def solve(steps=PARAMS['steps']):
    return ', '.join(k for k, rule in BUILDINGS.items()
                     if all(fare(rule, t) == s for t, s in zip(TIMES, steps))) or 'ไม่มี'


def check(steps=PARAMS['steps']):
    at = dict(zip(TIMES, steps))
    up = at[2.5] == at[3]                                       # a started hour already costs the whole hour
    if not up:
        return 'B' if at[9] == at[10.5] == 60 else 'ไม่มี'
    if at[5.5] == 60:
        return 'D' if at[10.5] == 60 else 'ไม่มี'
    if at[5.5] == 40:
        return 'A' if at[10.5] == 60 else 'E'
    return 'C'
