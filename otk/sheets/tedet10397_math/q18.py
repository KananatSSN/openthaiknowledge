"""ข้อ 18 — 9,405,000 and 9,045,000. The answer is the option number.

``check`` puts the three digits in place."""
from itertools import product

PARAMS = {'o': [360000, 360600, 390000, 390600, 399600]}
ANSWER = 1
VARIANTS = [{'o': [360600, 390000, 390600, 399600, 360000]}]


def solve(o=[360000, 360600, 390000, 390600, 399600]):
    good = sorted((int(''.join(t)) for t in product('0459', repeat=7) if t[0] == '9' and t[3] == '5' and t.count('0') == 4 and t.count('4') == 1), reverse=True)
    return o.index(good[0] - good[1]) + 1


def check(o=[360000, 360600, 390000, 390600, 399600]):
    numbers = set()
    for first in range(4, 10):
        base = first * 10 ** 6 + (first - 4) * 1000
        for p in (5, 4, 2, 1, 0):
            for d in range(1, 10):
                n = str(base + d * 10 ** p)
                if n.count('0') == 4 and n.count('4') == 1:
                    numbers.add(int(n))
    *_, second, first = sorted(numbers)
    return next(k for k, x in enumerate(o, 1) if second + x == first)

