"""ข้อ 15 — 0.7 · 30 = 21 households have fewer than 4 members, not 24, so statement 3 is the wrong one.

Table, as printed: 1–5 members with cumulative relative frequency 0.2, 0.3, 0.7, 0.9, 1.0. ``claims`` are the values in the
five statements; the answer lists the false ones. ``check`` writes out one number per household."""
from collections import Counter
from fractions import Fraction

PARAMS = {'n': 30, 'cum': (2, 3, 7, 9, 10), 'claims': (3, 3, 24, 9, 9)}
ANSWER = (3,)
VARIANTS = [{'n': 40}, {'claims': (2, 3, 21, 9, 9)}, {'cum': (1, 2, 4, 9, 10), 'claims': (4, 4, 12, 18, 6)}]


def solve(n, cum, claims):
    at = [Fraction(c * n, 10) for c in cum]              # cum is in tenths
    freq = [b - a for a, b in zip([0, *at], at)]
    median = next(i for i, c in enumerate(at, 1) if c > Fraction(n, 2))
    facts = (median, freq.index(max(freq)) + 1, at[2], n - at[2], at[1])
    return tuple(i for i, (f, c) in enumerate(zip(facts, claims), 1) if f != c)


def check(n, cum, claims):
    homes = [next(i for i, c in enumerate(cum, 1) if 10 * k < c * n) for k in range(n)]
    middle = Fraction(homes[(n - 1) // 2] + homes[n // 2], 2)
    facts = (middle, Counter(homes).most_common(1)[0][0], sum(h < 4 for h in homes),
             sum(h >= 4 for h in homes), sum(h <= 2 for h in homes))
    return tuple(i for i, (f, c) in enumerate(zip(facts, claims), 1) if f != c)
