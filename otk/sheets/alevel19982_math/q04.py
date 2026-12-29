"""ข้อ 4 — The table is that of ∼q: ก fails at p T, q F, while ข and ค hold.

``table`` holds p ∗ q for TT, TF, FT, FF; the answer lists the correct statements.
``check`` goes through the rows."""
from itertools import product

PARAMS = {'table': (False, True, False, True)}
ANSWER = 'ข, ค'
VARIANTS = [{'table': (True, False, True, False)}, {'table': (True, False, False, True)},
            {'table': (False, True, True, True)}]


def solve(table=(False, True, False, True)):
    tt, tf, ft, ff = table
    return ', '.join(k for k, t in (('ก', not tf), ('ข', tt != tf and ft != ff),
                                    ('ค', (tt, tf, ft, ff) == (False, True, False, True))) if t) or 'ไม่มี'


def check(table=(False, True, False, True)):
    rows = list(product((True, False), repeat=2))
    star = dict(zip(rows, table))
    first = all(q for p, q in rows if star[p, q] and p)
    second = all((not star[p, q]) == star[p, not q] for p, q in rows)
    third = all(star[p, q] == ((p and not q) or (not p and not q)) for p, q in rows)
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t) or 'ไม่มี'
