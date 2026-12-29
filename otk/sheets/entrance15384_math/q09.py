"""ข้อ 9 — adding c can be undone; the others fail for c = 0 or for one of the signs of c.

``check`` looks for counterexamples among small numbers."""
PARAMS = {'c': (-3, 4)}                         # c runs over this range, the end left out
ANSWER = '1'
VARIANTS = [{'c': (1, 4)}, {'c': (-3, 0)}]


def solve(c=(-3, 4)):
    zero, plus, minus = c[0] <= 0 < c[1], c[1] > 1, c[0] < 0
    truth = (True, not zero, not zero and not minus, not zero and not plus)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)


def check(c=(-3, 4)):
    trip = [(a, b, k) for a in range(-4, 5) for b in range(-4, 5) for k in range(*c)]
    truth = (all(a == b for a, b, k in trip if a + k == b + k), all(a == b for a, b, k in trip if a * k == b * k),
             all(a * k < b * k for a, b, k in trip if a < b), all(a * k > b * k for a, b, k in trip if a < b))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
