"""ข้อ 3 — comets every 10, 18 and 22 years, together in 1572: next together after lcm(10, 18, 22) = 990 years, in 2562 (options 1 and 4
both print it).

The answer is the year. ``check`` steps year by year.
"""

from math import lcm

PARAMS = {"start": 1572, "periods": (10, 18, 22)}
ANSWER = 2562
VARIANTS = [{"periods": (4, 6, 10)}, {"start": 2000}, {"periods": (7, 11, 13)}]


def solve(start=1572, periods=(10, 18, 22)):
    return start + lcm(*periods)


def check(start=1572, periods=(10, 18, 22)):
    y = start + 1
    while any((y - start) % p for p in periods):
        y += 1
    return y
