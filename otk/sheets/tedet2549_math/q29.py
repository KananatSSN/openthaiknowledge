"""ข้อ 29 — A gives 200 · 100 = 20,000. The answer is the option number.

``check`` books the advertisements; o lists the options as (fee, response)."""
from fractions import Fraction

PARAMS = {'o': ((100, 200), (60, 160), (80, 170), (120, 220), (350, 300))}
ANSWER = 1
VARIANTS = [{'o': ((60, 160), (100, 200), (80, 170), (120, 220), (350, 300))}]


def solve(o=((100, 200), (60, 160), (80, 170), (120, 220), (350, 300))):
    gain = [v * Fraction(300 - p, 2) for p, v in o]
    return gain.index(max(gain)) + 1


def check(o=((100, 200), (60, 160), (80, 170), (120, 220), (350, 300))):
    best, who = 0, None
    for k, (fee, response) in enumerate(o, 1):
        money, total = 300 - fee, 0
        while money >= 2:
            money -= 2
            total += response
        if total > best:
            best, who = total, k
    return who

