"""ข้อ 2 — a and b have the same sign, so p is true; q fails when both are negative (√a is not real). Only choice 3 is true.

``case`` says which a and b are allowed: 'same' sign as printed, 'positive', 'a<0<b' or 'b<0<a'. The answer lists the true
choices. ``check`` samples a and b."""
import math

PARAMS = {'case': 'same'}
ANSWER = (3,)
VARIANTS = [{'case': 'positive'}, {'case': 'a<0<b'}, {'case': 'b<0<a'}]


def choices(p, q):
    imp = lambda u, v: (not u) or v
    rows = (imp(p, q) or (q and not p), imp(not q, not p) and (not q or p), p and not q and imp(q, p),
            imp(imp(not p, q), p and q))
    return tuple(i for i, v in enumerate(rows, 1) if v)


def solve(case):
    return choices(case != 'a<0<b', case == 'positive')


def check(case):
    allowed = {'same': lambda a, b: a * b > 0, 'positive': lambda a, b: a > 0 and b > 0,
               'a<0<b': lambda a, b: a < 0 < b, 'b<0<a': lambda a, b: b < 0 < a}[case]
    values = [k / 2 for k in range(-9, 10) if k]
    p = q = True
    for a in values:
        for b in values:
            if allowed(a, b):
                p &= a >= b or 1 / a > 1 / b
                q &= min(a, b) > 0 and math.isclose(math.sqrt(a * b), math.sqrt(a) * math.sqrt(b))
    return choices(p, q)
