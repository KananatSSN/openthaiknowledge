"""ข้อ 30 — box plots for 100 men (155, 165, 175, 185, 190) and 100 women (155, 170, 175, 180, 185); each quarter block holds 25
people. ก: both medians 175, true. ข: at least 185 are about the men's top quarter, 25 of 200 = 12.5%, not 25%: false.
ค: 175 – 185 holds 25 men and 50 women, 75/200 = 37.5%: true. ง: 25 men below 165 and 25 women below 170: true. 3 statements.

The answer is how many statements hold. ``solve`` counts whole quarter blocks between the cut points;
``check`` builds 100 heights per group spread evenly inside each block and counts them."""

from fractions import Fraction

GROUPS = {'men': (155, 165, 175, 185, 190), 'women': (155, 170, 175, 180, 185)}
STATEMENTS = (('medians_equal',), ('share_at_least', 185, Fraction(25, 100)),
              ('share_between', 175, 185, Fraction(375, 1000)), ('equal_below', ('men', 165), ('women', 170)))
PARAMS = {'groups': GROUPS, 'n': 100, 'statements': STATEMENTS}
ANSWER = 3
VARIANTS = [{'statements': (('share_at_least', 185, Fraction(125, 1000)), ('medians_equal',))},
            {'statements': (('share_between', 175, 190, Fraction(1, 2)), ('equal_below', ('men', 175), ('women', 170)))},
            {'groups': {'men': (150, 160, 170, 180, 190), 'women': (140, 150, 160, 170, 180)},
             'statements': (('medians_equal',), ('share_at_least', 170, Fraction(375, 1000)))}]


def _block_count(s, n, lo, hi):
    """People with lo ≤ height ≤ hi, counting whole quarter blocks; None when a block is cut."""
    total = 0
    for a, b in zip(s, s[1:]):
        if lo <= a and b <= hi:
            total += n // 4
        elif b <= lo or a >= hi:
            continue
        else:
            return None
    return total


def _judge(statements, count, groups, n):
    out = 0
    big = 10 ** 6
    for st in statements:
        if st[0] == 'medians_equal':
            out += len({s[2] for s in groups.values()}) == 1
        elif st[0] == 'share_at_least':
            c = sum(count(s, st[1], big) for s in groups.values())
            out += abs(Fraction(c, n * len(groups)) - st[2]) < Fraction(2, 100)
        elif st[0] == 'share_between':
            c = sum(count(s, st[1], st[2]) for s in groups.values())
            out += abs(Fraction(c, n * len(groups)) - st[3]) < Fraction(2, 100)
        elif st[0] == 'equal_below':
            (g1, c1), (g2, c2) = st[1], st[2]
            out += abs(count(groups[g1], -big, c1) - count(groups[g2], -big, c2)) <= 2
    return out


def solve(groups=GROUPS, n=100, statements=STATEMENTS):
    return _judge(statements, lambda s, lo, hi: _block_count(s, n, lo, hi), groups, n)


def check(groups=GROUPS, n=100, statements=STATEMENTS):
    def spread(s):
        q = n // 4
        return [a + (b - a) * Fraction(2 * j + 1, 2 * q) for a, b in zip(s, s[1:]) for j in range(q)]
    data = {g: spread(s) for g, s in groups.items()}
    lookup = {s: data[g] for g, s in groups.items()}
    count = lambda s, lo, hi: sum(1 for x in lookup[s] if lo <= x <= hi)
    return _judge(statements, count, groups, n)
