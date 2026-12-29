"""ข้อ 18 — With position r(n + 1)/4, Q₃ lies at 15.75, strictly between two different scores, so exactly 5 scores exceed 77.5.

n scores, all different. The answer lists the options (1)–(5) that must hold; their claimed counts
(4 below Q₁, 9 between, 5 above Q₃) stay as printed. ``check`` measures random data."""
import random

PARAMS = {'n': 20}
ANSWER = '3'
VARIANTS = [{'n': 16}, {'n': 23}, {'n': 12}]


def solve(n=20):
    q1, r1 = divmod(n + 1, 4)
    q3, r3 = divmod(3 * (n + 1), 4)
    below, above = q1 - (r1 == 0), n - q3
    at = (r1 == 0) + (r3 == 0)
    truth = (below == 4, n - below - above - at == 9, above == 5, r3 == 0, False)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'


def check(n=20):
    rng, keep = random.Random(n), [True] * 5
    for _ in range(300):
        xs = sorted(rng.sample(range(1000), n))

        def quartile(r):
            whole, part = divmod(r * (n + 1), 4)
            return xs[whole - 1] + (xs[whole] - xs[whole - 1]) * part / 4

        lo, hi = quartile(1), quartile(3)
        facts = (sum(x < lo for x in xs) == 4, sum(lo < x < hi for x in xs) == 9,
                 sum(x > hi for x in xs) == 5, hi in xs, xs[-1] - xs[0] == hi - lo)
        keep = [k and f for k, f in zip(keep, facts)]
    return ', '.join(str(i) for i, t in enumerate(keep, 1) if t) or 'ไม่มี'
