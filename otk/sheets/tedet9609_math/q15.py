"""ข้อ 15 — The least yield for each rai is 700/6 in 2014. The answer is the option number.

``check`` tests every statement; o lists them."""
from fractions import Fraction

PARAMS = {'o': ['most', 'drop', 'grow', 'least', 'total']}
ANSWER = 4
VARIANTS = [{'o': ['drop', 'grow', 'least', 'total', 'most']}]


def solve(o=['most', 'drop', 'grow', 'least', 'total']):
    land, trees, crop = [5, 5, 6, 7, 8], [4000, 3500, 5500, 6000, 8000], [650, 850, 700, 900, 1000]
    year = range(5)
    true = {'most': max(year, key=lambda k: Fraction(trees[k], land[k])) == 4, 'drop': sum(crop[k] < crop[k - 1] for k in range(1, 5)) == 1,
            'grow': all(trees[k] > trees[k - 1] for k in range(1, 5) if land[k] > land[k - 1]), 'least': min(year, key=lambda k: Fraction(crop[k], land[k])) == 0, 'total': sum(crop) == 4100}
    return next(k for k, x in enumerate(o, 1) if not true[x])


def check(o=['most', 'drop', 'grow', 'least', 'total']):
    rows = [(5, 4000, 650), (5, 3500, 850), (6, 5500, 700), (7, 6000, 900), (8, 8000, 1000)]
    a, b, c = rows[0]
    wrong = set()
    if any(z * a < c * x for x, _, z in rows):
        wrong.add('least')
    x, y, _ = rows[4]
    if any(t * x > y * s for s, t, _ in rows):
        wrong.add('most')
    pairs = list(zip(rows, rows[1:]))
    if len([1 for p, r in pairs if r[2] < p[2]]) != 1:
        wrong.add('drop')
    if [1 for p, r in pairs if r[0] > p[0] and r[1] <= p[1]]:
        wrong.add('grow')
    if sum(z for _, _, z in rows) != 4100:
        wrong.add('total')
    assert len(wrong) == 1
    return o.index(wrong.pop()) + 1

