"""ข้อ 1.25 — x − x/4 − 10000 = x/3 + 5000 gives x = 36000: the son gets 9000, the daughter 10000 (19000 together, 1000 more), and the
father keeps 17000, not 14000 (statement 2 is false).

The answer is the false statement. ``check`` tries amounts."""

from fractions import Fraction

PARAMS = {'son': (1, 4), 'daughter': 10000, 'keep': (1, 3), 'more': 5000}
ANSWER = 2
VARIANTS = [{'more': 6000}, {'daughter': 8000}, {'son': (1, 6)}]


def solve(son=(1, 4), daughter=10000, keep=(1, 3), more=5000):
    x = (daughter + more) / (1 - Fraction(*son) - Fraction(*keep))
    s = x * Fraction(*son)
    left = x - s - daughter
    sts = [s + daughter == 19000, left == 14000, daughter - s == 1000, s == 9000]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(son=(1, 4), daughter=10000, keep=(1, 3), more=5000):
    for x in range(1, 10 ** 6):
        s = Fraction(x * son[0], son[1])
        left = x - s - daughter
        if left == Fraction(x * keep[0], keep[1]) + more:
            sts = [s + daughter == 19000, left == 14000, daughter - s == 1000, s == 9000]
            bad = [i + 1 for i, s in enumerate(sts) if not s]
            return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
    return None
