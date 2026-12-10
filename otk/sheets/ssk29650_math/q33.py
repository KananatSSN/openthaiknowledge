"""ข้อ 1.33 — the sugars are 2.625, 2.15, 2.6 and 2.275 g: only "green tea has more than anchan" holds (statement 4).

The answer is the true statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'s': ((0, 21, 8), (0, 43, 20), (2, 3, 5), (2, 11, 40))}
ANSWER = 4
VARIANTS = [{'s': ((0, 21, 8), (0, 43, 20), (2, 4, 5), (2, 11, 40))}, {'s': ((0, 15, 8), (0, 43, 20), (2, 3, 5), (2, 11, 40))}, {'s': ((0, 21, 8), (0, 53, 20), (2, 3, 5), (2, 11, 40))}]


def solve(s=((0, 21, 8), (0, 43, 20), (2, 3, 5), (2, 11, 40))):
    v = [w + Fraction(a, b) for w, a, b in s]
    sts = [v[0] == min(v), v[2] == max(v), v[0] < v[1], v[3] > v[1]]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(s=((0, 21, 8), (0, 43, 20), (2, 3, 5), (2, 11, 40))):
    v = [w + a / b for w, a, b in s]
    sts = [all(v[0] <= x for x in v), all(v[2] >= x for x in v), v[1] - v[0] > 0, v[3] - v[1] > 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
