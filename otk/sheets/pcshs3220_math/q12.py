"""ข้อ 12 — with Kaew's lap K: K/2 + K + (K + 10) = 40 gives K = 12, so laps take 6, 12 and 22 minutes; they meet at the start after
ค.ร.น. = 132 minutes.

The answer is the time. ``check`` steps minute by minute."""

from fractions import Fraction

PARAMS = {'total': 40, 'more': 10}
ANSWER = 132
VARIANTS = [{'total': 50}, {'more': 5}, {'total': 65, 'more': 15}]
NOTE = 'Variants keep every lap a whole number of minutes.'


def solve(total=40, more=10):
    import math
    K = Fraction(2 * (total - more), 5)
    laps = [K / 2, K, K + more]
    assert all(x.denominator == 1 for x in laps)
    return math.lcm(*[int(x) for x in laps])


def check(total=40, more=10):
    K = next(k for k in range(2, 1000, 2) if k // 2 + k + k + more == total)
    laps = (K // 2, K, K + more)
    t = 1
    while any(t % x for x in laps):
        t += 1
    return t
