"""ข้อ 27 — 20 scores are below 49 and 20 above 50, so the middle five are each 49 or 50; the median (the 23rd)
is 49 or 50, and two members of S can be the median.

The answer is how many members of S can be the median. ``check`` tries every split of the middle scores."""

from fractions import Fraction

PARAMS = {'n': 45, 'below': 20, 'above': 20, 'lo': 49, 'hi': 50,
          'S': (Fraction(97, 2), 49, Fraction(99, 2), 50, Fraction(101, 2))}
ANSWER = 2
VARIANTS = [{'n': 44, 'below': 20, 'above': 20}, {'n': 46, 'below': 20, 'above': 22},
            {'hi': 51, 'S': (49, 50, 51, Fraction(101, 2))}]


def solve(n=45, below=20, above=20, lo=49, hi=50, S=()):
    middle = n - below - above                        # every middle score is an integer in [lo, hi]
    if n % 2:
        possible = set(range(lo, hi + 1)) if below < (n + 1) // 2 <= below + middle else set()
    else:
        i, j = n // 2, n // 2 + 1
        if below < i and j <= below + middle:
            possible = {Fraction(a + b, 2) for a in range(lo, hi + 1) for b in range(a, hi + 1)}
        else:
            possible = set()
    return sum(1 for s in S if s in possible)


def check(n=45, below=20, above=20, lo=49, hi=50, S=()):
    from itertools import combinations_with_replacement
    middle = n - below - above
    medians = set()
    for mids in combinations_with_replacement(range(lo, hi + 1), middle):
        data = [lo - 1] * below + sorted(mids) + [hi + 1] * above
        medians.add(Fraction(data[n // 2]) if n % 2 else Fraction(data[n // 2 - 1] + data[n // 2], 2))
    return sum(1 for s in S if s in medians)
