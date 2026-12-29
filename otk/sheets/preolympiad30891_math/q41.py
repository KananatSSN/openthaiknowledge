"""ข้อ 41 — a = −1, b = 1 breaks (a); adding the same c keeps an inequality, so only (b) is true.

The answer lists the true statements. ``check`` searches integers up to ``n`` for counterexamples."""

PARAMS = {'n': 5}
ANSWER = 'b'
VARIANTS = [{'n': 3}, {'n': 7}, {'n': 9}]


def solve(n=5):
    a, b = -1, n                                 # a < b and a < 0, yet b > 0
    first = not (a < b and a < 0 and not b < 0)
    second = True                                # (b + c) − (a + c) = b − a > 0
    return ', '.join(k for k, t in (('a', first), ('b', second)) if t)


def check(n=5):
    R = range(-n, n + 1)
    first = all(b < 0 for a in R for b in R if a < b and a < 0)
    second = all(a + c < b + c for a in R for b in R for c in R if a < b and c < 0)
    return ', '.join(k for k, t in (('a', first), ('b', second)) if t)
