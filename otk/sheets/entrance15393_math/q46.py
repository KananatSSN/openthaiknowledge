"""ข้อ 46 — cb = 1 − b and cb(1 + b) = 1/2 give b² = 1/2, so c − 2b = (1 − 2b²)/b − 1 = −1.

``check`` runs the sequence for both signs of b."""
from math import sqrt

PARAMS = {'limit': 2, 'a3': 1.5}
ANSWER = 1
VARIANTS = [{'limit': 2.5, 'a3': 1.375}]


def solve(limit=2, a3=1.5):
    b2 = 1 - (a3 - 1) / (limit - 1)
    m = limit - 1                               # c − 2b = (m − 2b²)/b − m, and m = 2b² here
    return m if abs(m - 2 * b2) < 1e-12 else None


def check(limit=2, a3=1.5):
    out = []
    for s in (1, -1):
        b = s * sqrt(1 - (a3 - 1) / (limit - 1))
        c = (a3 - 1) / (b + b * b)
        a = [1]
        for n in range(1, 400):
            a.append(a[-1] + c * b ** n)
        if abs(a[2] - a3) < 1e-9 and abs(a[-1] - limit) < 1e-9:
            out.append(abs(c - 2 * b))
    return out[0] if len(out) == 2 and abs(out[0] - out[1]) < 1e-9 else None
