"""ข้อ 11 — The product is always a power of 2 and at most 4⁵ = 1024, so only 256 is possible (15 · 2⁵ of the 6⁵ throws).

``check`` lists the throws of the three different numbers; throws is the 5. The answer is the option with its probability."""
from fractions import Fraction
from itertools import product
from math import comb, prod

PARAMS = {'throws': 5}
ANSWER = (256, Fraction(15, 243))
VARIANTS = [{'throws': 4}]


def solve(throws=5):
    # 2⁸: the exponents 0, 1, 2 lack 2 · throws − 8 from the largest sum
    lack = 2 * throws - 8
    ways = sum(comb(throws, two) * comb(throws - two, lack - 2 * two) for two in range(lack // 2 + 1))
    return (256, Fraction(ways, 3 ** throws))


def check(throws=5):
    count = dict.fromkeys((100, 120, 216, 256, 768), 0)
    for t in product((1, 2, 4), repeat=throws):
        if prod(t) in count:
            count[prod(t)] += 1
    best = max(count, key=count.get)
    return (best, Fraction(count[best], 3 ** throws))

