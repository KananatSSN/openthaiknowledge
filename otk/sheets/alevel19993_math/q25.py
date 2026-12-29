"""ข้อ 25 — a = 8/20 = 40%, b = 7/15 ≈ 46.7% and c = 10/15 ≈ 66.7%, so a < b < c.

``check`` compares boys per girl, which has the same order."""
from fractions import Fraction

PARAMS = {'boys': (8, 7, 10), 'girls': (12, 8, 5)}
ANSWER = 'a < b < c'
VARIANTS = [{'boys': (8, 12, 10)}, {'girls': (3, 8, 5)}, {'boys': (9, 3, 6), 'girls': (3, 9, 6)}]


def solve(boys=(8, 7, 10), girls=(12, 8, 5)):
    share = {k: Fraction(m, m + f) for k, m, f in zip('abc', boys, girls)}
    assert len(set(share.values())) == 3
    return ' < '.join(sorted(share, key=share.get))


def check(boys=(8, 7, 10), girls=(12, 8, 5)):
    return ' < '.join(k for _, k in sorted((m / f, k) for k, m, f in zip('abc', boys, girls)))
