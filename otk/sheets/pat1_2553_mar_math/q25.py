"""ข้อ 25 — of C and D one is true (C says D lies), so A lies. Then B lies, E is true, D lies and C is true: choice 1.

``accused`` is the person that E calls a liar. The answer lists every way it can be, as the names of those who tell the truth.
``check`` goes through all 32 cases."""
from itertools import product

PARAMS = {'accused': 'B'}
ANSWER = ('CE',)
VARIANTS = [{'accused': 'A'}, {'accused': 'C'}, {'accused': 'D'}]


def solve(accused):
    out = []
    for D in (True, False):
        C, E, A, B = not D, not D, False, False           # A and B always lie
        if E == (not {'A': A, 'B': B, 'C': C, 'D': D}[accused]):
            out.append(''.join(n for n, v in zip('ABCDE', (A, B, C, D, E)) if v))
    return tuple(sorted(out))


def check(accused):
    out = []
    for A, B, C, D, E in product((0, 1), repeat=5):
        who = dict(zip('ABCDE', (A, B, C, D, E)))
        if (A == (1 - C) * (1 - D) and B == A * C and C == 1 - D and D == 1 - E and E == 1 - who[accused]):
            out.append(''.join(n for n in 'ABCDE' if who[n]))
    return tuple(sorted(out))
