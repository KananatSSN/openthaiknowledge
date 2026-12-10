"""ข้อ 3 — groups of 3 boys and 6 girls mean twice as many girls; 18 more girls gives 18 boys and 36 girls, so 9 equal groups have
2 boys and 4 girls (option 2).

The answer is the option. ``opts`` are (boys, girls) per group. ``check`` tries class sizes."""

from fractions import Fraction

PARAMS = {'more': 18, 'grp': (3, 6), 'k': 9, 'opts': ((1, 2), (2, 4), (3, 5), (4, 6))}
ANSWER = 2
VARIANTS = [{'more': 27}, {'k': 6, 'opts': ((1, 2), (3, 6), (3, 5), (4, 6))}, {'more': 36, 'opts': ((1, 2), (2, 4), (4, 8), (4, 6))}]


def solve(more=18, grp=(3, 6), k=9, opts=((1, 2), (2, 4), (3, 5), (4, 6))):
    b = Fraction(more * grp[0], grp[1] - grp[0])
    g = b + more
    pick = (b / k, g / k)
    return opts.index(pick) + 1 if pick in opts else None


def check(more=18, grp=(3, 6), k=9, opts=((1, 2), (2, 4), (3, 5), (4, 6))):
    for b in range(1, 1000):
        g = b + more
        if b * grp[1] == g * grp[0] and b % k == 0 and g % k == 0:
            pick = (b // k, g // k)
            return opts.index(pick) + 1 if pick in opts else None
    return None
