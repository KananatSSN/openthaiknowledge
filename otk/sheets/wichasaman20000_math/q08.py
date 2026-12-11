"""ข้อ 8 — a box plot shows min 60, Q₁ 67, median 75, Q₃ 88, max 100. The median, Q₃, a top score of 100 and about half the
scores between Q₁ and Q₃ can all be read off; the mean cannot, so "the mean is 75" is the statement that does
not follow.

The answer is the index (1-based) of the one statement that does not follow from the plot. ``solve``
reads each statement off the summary; ``check`` builds data sets with exactly that summary (quartiles at
positions (n + 1)/4, …) and keeps the statements that hold in all of them."""

import random

SUMMARY = (60, 67, 75, 88, 100)
STATEMENTS = (('mean', 75), ('median', 75), ('max_scored', 100), ('q3', 88), ('middle_half', (67, 88)))
PARAMS = {'summary': SUMMARY, 'statements': STATEMENTS}
ANSWER = 1
VARIANTS = [{'statements': (('median', 75), ('q1', 70), ('q3', 88))},
            {'statements': (('min_scored', 60), ('max_scored', 100), ('median', 80), ('q1', 67))},
            {'summary': (10, 20, 30, 40, 50), 'statements': (('q1', 20), ('mean', 30), ('median', 30))}]


def solve(summary=SUMMARY, statements=STATEMENTS):
    lo, q1, med, q3, hi = summary
    known = {'median': med, 'q1': q1, 'q3': q3, 'max_scored': hi, 'min_scored': lo, 'middle_half': (q1, q3)}
    wrong = [i + 1 for i, (kind, v) in enumerate(statements) if known.get(kind) != v]
    return wrong[0] if len(wrong) == 1 else None


def _dataset(summary, rng, k=100):
    lo, q1, med, q3, hi = summary
    n = 4 * k + 3                                   # positions k+1, 2k+2, 3k+3 are the quartiles
    cuts = [lo, q1, med, q3, hi]
    data = [lo]
    for (a, b), m in zip(zip(cuts, cuts[1:]), (k - 1, k, k, k - 1)):
        data += sorted(rng.uniform(a, b) for _ in range(m)) + [b]
    assert len(data) == n
    return data


def check(summary=SUMMARY, statements=STATEMENTS):
    rng = random.Random(1)
    sets = [_dataset(summary, rng) for _ in range(4)]
    def holds(kind, v, d):
        s = sorted(d)
        n = len(s)
        q = lambda p: s[round(p * (n + 1)) - 1]
        if kind == 'mean':
            return abs(sum(s) / n - v) < 1e-9
        if kind == 'median':
            return q(0.5) == v
        if kind == 'q1':
            return q(0.25) == v
        if kind == 'q3':
            return q(0.75) == v
        if kind == 'max_scored':
            return v in s and max(s) == v
        if kind == 'min_scored':
            return v in s and min(s) == v
        if kind == 'middle_half':
            share = sum(1 for x in s if v[0] <= x <= v[1]) / n
            return abs(share - 0.5) < 0.02
    wrong = [i + 1 for i, (kind, v) in enumerate(statements) if not all(holds(kind, v, d) for d in sets)]
    return wrong[0] if len(wrong) == 1 else None
