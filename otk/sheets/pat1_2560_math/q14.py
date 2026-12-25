"""ข้อ 14 — the stem allows all xᵢ equal; both spreads are then 0, so ก and ข are not always true, and shifting never changes
a standard deviation. All three are wrong, as keyed.

y = px + q. With ``equal_ok`` False (data not all equal) ก and ข hold and the answer would be 'กข'. ``check`` tests the
statements on lists of data."""
import math

PARAMS = {'p': 2, 'q': 1, 'equal_ok': True}
ANSWER = 'ไม่มี'
VARIANTS = [{'equal_ok': False}, {'p': 1, 'equal_ok': False}, {'q': 0, 'equal_ok': False}]


def solve(p, q, equal_ok):
    a = p > 1 and not equal_ok                           # mean deviation is multiplied by p
    b = q > 0 and not equal_ok                           # pσ/(pμ + q) < σ/μ
    return ('ก' if a else '') + ('ข' if b else '') or 'ไม่มี'


def check(p, q, equal_ok):
    sets = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [3] * 9 + [40], [0.5, 0.5, 1, 1, 2, 2, 7, 7, 8, 9]]
    if equal_ok:
        sets.append([4] * 10)
    mean = lambda v: sum(v) / len(v)
    md = lambda v: mean([abs(t - mean(v)) for t in v])
    sd = lambda v: math.sqrt(mean([(t - mean(v)) ** 2 for t in v]))
    ok = [True] * 3
    for x in sets:
        y, z = [p * t + q for t in x], [p * (t + 1) + q for t in x]
        ok[0] &= md(y) > md(x) + 1e-12
        ok[1] &= sd(y) / mean(y) < sd(x) / mean(x) - 1e-12
        ok[2] &= sd(z) > sd(y) + 1e-9
    return ''.join(n for n, t in zip('กขค', ok) if t) or 'ไม่มี'
