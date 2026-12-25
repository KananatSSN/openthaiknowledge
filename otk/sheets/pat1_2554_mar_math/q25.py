"""ข้อ 25 — the area 0.5 − 0.041 = 0.459 gives z = −1.74: 2500 − 1.74·500 = 1630 hours = 326 days.

``part`` and ``hours`` are the 0.041 and 5. ``solve`` reads the printed table; ``check`` computes the normal curve and takes whole days."""
import math

PARAMS = {'part': 0.041, 'hours': 5}
ANSWER = 326
VARIANTS = [{'part': 0.033}, {'part': 0.075}, {'hours': 10}]
TABLE = {0.41: 1.34, 0.425: 1.44, 0.438: 1.54, 0.459: 1.74, 0.467: 1.84}


def solve(part, hours):
    z = TABLE[round(0.5 - part, 3)]
    return round((2500 - z * 0.2 * 2500) / hours, 6)


def check(part, hours):
    broken = lambda day: (1 + math.erf((day * hours / 2500 - 1) / 0.2 / math.sqrt(2))) / 2
    day = 0
    while broken(day + 1) <= part:
        day += 1
    return day
