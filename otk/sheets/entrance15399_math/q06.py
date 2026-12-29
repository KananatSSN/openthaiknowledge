"""ข้อ 6 — x = |y| + 2 gives one x for each y. The others repeat a y with two values of x.

``check`` lists pairs."""
PARAMS = {'both': False}                        # |y| = x − 2, or |y| = |x| − 2
ANSWER = '3'
VARIANTS = [{'both': True}]


def solve(both=False):
    return 'ไม่มี' if both else '3'


def check(both=False):
    G = [k / 2 for k in range(-12, 13)]
    rels = ([(x, y) for x in (1, 2, 3) for y in (1, 2, 3) if y > x], [(x, y) for x in G for y in G if x * x * y == 1],
            [(x, y) for x in G for y in G if abs(y) == (abs(x) if both else x) - 2],
            [(x, y) for x in range(-2, 3) for y in range(-2, 3) if y == abs(x) - 2])
    return ', '.join(str(i) for i, r in enumerate(rels, 1) if len({y for x, y in r}) == len(r)) or 'ไม่มี'
