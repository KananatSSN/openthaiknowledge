"""ข้อ 16 — 58.74 < 73.63 < 82.9 < 123.045 < 215.94 < 473.801 (option 2).

The sequence has two blanks; each option is the pair to fill them. The answer is the 1-based option that keeps the sequence increasing. ``check`` compares in thousandths as integers."""

from fractions import Fraction

PARAMS = {'seq': [58.74, None, 82.9, 123.045, None, 473.801], 'opts': [(76.33, 120.49), (73.63, 215.94), (60.12, 105.47), (58.07, 243.052)]}
ANSWER = 2
VARIANTS = [{'opts': [(73.63, 215.94), (60.12, 105.47), (58.07, 243.052), (76.33, 120.49)]}, {'opts': [(76.33, 220.49), (73.63, 115.94), (60.12, 105.47), (58.07, 243.052)]}, {'opts': [(76.33, 120.49), (73.63, 95.94), (60.12, 135.47), (58.07, 243.052)]}]


def solve(seq=[58.74, None, 82.9, 123.045, None, 473.801], opts=[(76.33, 120.49), (73.63, 215.94), (60.12, 105.47), (58.07, 243.052)]):
    ok = []
    for i, pair in enumerate(opts):
        it = iter(pair)
        s = [Fraction(str(x)) if x is not None else Fraction(str(next(it))) for x in seq]
        if all(s[k] < s[k + 1] for k in range(len(s) - 1)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None


def check(seq=[58.74, None, 82.9, 123.045, None, 473.801], opts=[(76.33, 120.49), (73.63, 215.94), (60.12, 105.47), (58.07, 243.052)]):
    ok = []
    for i, (p, q) in enumerate(opts):
        blanks = [p, q]
        s = []
        for x in seq:
            s.append(round((blanks.pop(0) if x is None else x) * 1000))
        if s == sorted(s) and len(set(s)) == len(s):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
