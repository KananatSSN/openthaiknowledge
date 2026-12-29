"""ข้อ 37 — Three blocks round the circle: 2!·3!·2!·1! of the 5! arrangements.

``check`` lists the circles with one bulb fixed."""
from itertools import permutations
from math import factorial

PARAMS = {'reds': 3}
ANSWER = 1 / 5
VARIANTS = [{'reds': 2}]


def solve(reds=3):
    return 2 * factorial(reds) * 2 / factorial(reds + 2)


def check(reds=3):
    rest = 'r' * reds + 'g' * 2                 # the yellow bulb is fixed
    good = n = 0
    for p in permutations(rest):
        c = ('y',) + p
        n += 1
        good += sum(a != b for a, b in zip(c, c[1:] + c[:1])) == 3
    return good / n
