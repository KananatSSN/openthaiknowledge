"""ข้อ 21 — 11450 baht: Nat pays 10877.50 (572.50 off), Pan 12595, so Nat pays 1717.50 less, not 1718.50 (statement 2 is false);
Pan's interest is 10%, and 2 × 6183 is 8% interest.

The answer is the false statement. Money is in satang. ``check`` recomputes each statement with floats."""

from fractions import Fraction

PARAMS = {'pot': 225000, 'tv': 920000, 'off': 5, 'inst': (5, 251900), 'two': (2, 618300)}
ANSWER = 2
VARIANTS = [{'inst': (5, 252000)}, {'two': (2, 620000)}, {'off': 10}]


def solve(pot=225000, tv=920000, off=5, inst=(5, 251900), two=(2, 618300)):
    p = pot + tv
    nat = Fraction(p * (100 - off), 100)
    pan = inst[0] * inst[1]
    sts = [p - nat == 57250, pan - nat == 171850, Fraction(pan - p, p) == Fraction(1, 10), Fraction(two[0] * two[1] - p, p) == Fraction(8, 100)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(pot=225000, tv=920000, off=5, inst=(5, 251900), two=(2, 618300)):
    p = (pot + tv) / 100
    nat = p * (1 - off / 100)
    pan = inst[0] * inst[1] / 100
    sts = [abs(p - nat - 572.5) < 1e-9, abs(pan - nat - 1718.5) < 1e-9, abs((pan - p) / p - 0.10) < 1e-9,
           abs((two[0] * two[1] / 100 - p) / p - 0.08) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
