"""ข้อ 7 — The sums are 1, 3, 9, 33, 153, … and n! ends in 0 from 5! on: the range is {1, 3, 9} with sum 13.

``check`` computes the sums; first is the first factorial used."""
PARAMS = {'first': 1}
ANSWER = 13
VARIANTS = [{'first': 2}]


def solve(first=1):
    units, total = set(), 0
    for f in (1, 2, 6, 24, 120)[first - 1:]:
        total += f
        units.add(total % 10)
    return sum(units)


def check(first=1):
    units, total, f = set(), 0, 1
    for n in range(1, 40):
        f *= n
        if n >= first:
            total += f
            units.add(int(str(total)[-1]))
    return sum(units)
