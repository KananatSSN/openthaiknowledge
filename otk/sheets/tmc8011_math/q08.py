"""ข้อ 8 — The second curve covers [t, m], so the domain must avoid t, m and what lies between; the first has no points at i and c: (i, t) ∪ (m, c).

``check`` counts the points of the graph above sample values; closed = False opens the ends of the second curve."""
PARAMS = {'closed': True}
ANSWER = 'ง'
VARIANTS = [{'closed': False}]


def solve(closed=True):
    return 'ง' if closed else 'ข, ง'


def check(closed=True):
    # i, t, m, c = 0, 10, 20, 30; the two crossings inside (t, m) do not matter for the intervals
    def points(x):
        return (0 < x < 30) + (10 <= x <= 20 if closed else 10 < x < 20)
    q = [k / 2 for k in range(0, 61)]
    options = ([x for x in q if x <= 10 or x >= 20], [x for x in q if 0 < x <= 10 or 20 <= x < 30], [x for x in q if 10 < x < 20],
               [x for x in q if 0 < x < 10 or 20 < x < 30], [x for x in q if 10 < x < 30 and x != 20])
    return ', '.join(k for k, d in zip('กขคงจ', options) if all(points(x) == 1 for x in d))
