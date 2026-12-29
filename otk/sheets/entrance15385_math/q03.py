"""ข้อ 3 — |t| = t holds whenever t ≥ 0; the other equations have 0, 1 and 2 solutions.

``check`` counts solutions among halves: a set with many is infinite."""
PARAMS = {'c': 5}                               # |x| = x ± c in the first two
ANSWER = '4'
VARIANTS = [{'c': 0}]


def solve(c=5):
    return '4' if c else '1, 2, 4'


def check(c=5):
    xs = [k / 2 for k in range(-200, 201)]
    counts = (sum(abs(x) == x - c for x in xs), sum(abs(x) == x + c for x in xs), sum(x * x - 2 * abs(x) - 3 == 0 for x in xs),
              sum(x != -1 and (x - 1) / (x + 1) >= 0 for x in xs))
    return ', '.join(str(i) for i, n in enumerate(counts, 1) if n > 50)
