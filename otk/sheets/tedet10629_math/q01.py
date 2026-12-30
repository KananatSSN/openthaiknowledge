"""ข้อ 1 — Remainders 2, 2, 2, 2 and 1. The answer is the option number.

``check`` takes away again and again; o lists the divisions."""
PARAMS = {'o': [(34, 4), (74, 9), (38, 6), (44, 7), (65, 8)]}
ANSWER = 5
VARIANTS = [{'o': [(74, 9), (38, 6), (44, 7), (65, 8), (34, 4)]}]


def solve(o=[(34, 4), (74, 9), (38, 6), (44, 7), (65, 8)]):
    r = [a % b for a, b in o]
    return next(k for k, x in enumerate(r, 1) if r.count(x) == 1)


def check(o=[(34, 4), (74, 9), (38, 6), (44, 7), (65, 8)]):
    kinds = {}
    for k, (a, b) in enumerate(o, 1):
        while a >= b:
            a -= b
        kinds.setdefault(a, []).append(k)
    (odd,), = (v for v in kinds.values() if len(v) == 1)
    return odd

