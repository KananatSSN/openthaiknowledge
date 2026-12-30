"""ข้อ 28 — 431 · 52 and 245 · 13. The answer is the option number.

``check`` builds the products; o lists the options."""
from itertools import permutations

PARAMS = {'o': [16877, 18967, 19077, 19117, 19227]}
ANSWER = 5
VARIANTS = [{'o': [18967, 19077, 19117, 19227, 16877]}]


def solve(o=[16877, 18967, 19077, 19117, 19227]):
    p = [(100 * a + 10 * b + c) * (10 * d + e) for a, b, c, d, e in permutations(range(1, 6))]
    return o.index(max(p) - min(p)) + 1


def check(o=[16877, 18967, 19077, 19117, 19227]):
    high = low = None
    for two in range(12, 55):
        digits = [x for x in '12345' if x not in str(two)]
        if len(digits) != 3 or not set(str(two)) <= set('12345'):
            continue
        big, small = two * int(''.join(reversed(digits))), two * int(''.join(digits))
        high = big if high is None else max(high, big)
        low = small if low is None else min(low, small)
    return next(k for k, x in enumerate(o, 1) if low + x == high)

