"""ข้อ 1.24 — the middle two add to 74 and all four to 146, so the ends add to 72 and differ by 12: the top score is 42.

The answer is the highest score. ``check`` tries every set of four scores."""

from fractions import Fraction

PARAMS = {'med': 37, 'mean': (73, 2), 'rng': 12}
ANSWER = 42
VARIANTS = [{'rng': 16}, {'mean': (75, 2)}, {'med': 40, 'mean': (79, 2), 'rng': 10}]


def solve(med=37, mean=(73, 2), rng=12):
    ends = 4 * Fraction(*mean) - 2 * med
    v = (ends + rng) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(med=37, mean=(73, 2), rng=12):
    out = set()
    for a in range(0, 100):
        d = a + rng
        for b in range(a, med + 1):
            c = 2 * med - b
            if b <= c <= d and Fraction(a + b + c + d, 4) == Fraction(*mean):
                out.add(d)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)
