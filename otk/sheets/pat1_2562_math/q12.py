"""ข้อ 12 — ก gives a < b, ข gives b < d, and ค factors as (3ᵃ − 3ᶜ)(2ᵃ + 3ᶜ) > 0, so c < a. The two largest are b and d.

``turns`` says whether each inequality is as printed (1) or reversed (−1). The answer is the printed sum that is always
greatest, or None. ``solve`` orders the letters; ``check`` tests the printed powers on every choice of numbers 1–5."""
from itertools import permutations

PARAMS = {'turns': (1, 1, 1)}
ANSWER = 'b + d'
VARIANTS = [{'turns': (-1, -1, -1)}, {'turns': (1, 1, -1)}, {'turns': (-1, 1, 1)}]
SUMS = ('ab', 'bd', 'ac', 'cd', 'ad')


def best(cases):
    tops = None
    for v in cases:
        top = max(v[p] + v[q] for p, q in SUMS)
        now = {s for s in SUMS if v[s[0]] + v[s[1]] == top}
        tops = now if tops is None else tops & now
    return ' + '.join(tops.pop()) if tops and len(tops) == 1 else None


def solve(turns):
    s, t, u = turns
    orders = [dict(zip('abcd', p)) for p in permutations((1, 2, 4, 8))]
    return best(v for v in orders if (v['b'] - v['a']) * s > 0 and (v['d'] - v['b']) * t > 0 and (v['a'] - v['c']) * u > 0)


def check(turns):
    s, t, u = turns

    def fits(a, b, c, d):
        return ((2 ** b - 2 ** a) * s > 0 and (2 ** b * 3 ** d - 2 ** d * 3 ** b) * t > 0
                and (6 ** a - 9 ** c - 3 ** c * (2 ** a - 3 ** a)) * u > 0)
    return best(dict(zip('abcd', p)) for p in permutations(range(1, 6), 4) if fits(*p))
