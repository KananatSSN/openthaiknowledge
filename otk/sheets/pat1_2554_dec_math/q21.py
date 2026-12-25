"""ข้อ 21 — the mean is 575/25 = 23. P₈₈ is the 22nd value: 29.5 + 5·(1/4) = 30.75. The difference is 7.75.

Classes 10–14, 15–19, …, with frequencies ``freq``; ``pct`` is the 88. ``check`` spreads the scores and bisects the ogive."""
from fractions import Fraction

PARAMS = {'freq': (2, 5, 8, 6, 4), 'pct': 88}
ANSWER = Fraction(31, 4)
VARIANTS = [{'pct': 60}, {'freq': (4, 6, 8, 5, 2)}, {'pct': 28}]


def solve(freq, pct):
    n = sum(freq)
    mean = Fraction(sum(f * (12 + 5 * i) for i, f in enumerate(freq)), n)
    need, i = Fraction(n * pct, 100), 0
    while need > freq[i]:
        need -= freq[i]
        i += 1
    return abs(mean - (Fraction(19, 2) + 5 * i + 5 * need / freq[i]))


def check(freq, pct):
    n = sum(freq)
    mean = sum([12 + 5 * i for i, f in enumerate(freq) for _ in range(f)]) / n
    below = lambda x: sum(f * min(1.0, max(0.0, (x - 9.5 - 5 * i) / 5)) for i, f in enumerate(freq))
    lo, hi = 9.5, 34.5
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if below(x) < n * pct / 100 else (lo, x)
    return abs(mean - lo)
