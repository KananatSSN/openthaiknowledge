"""ข้อ 20 — the sum is 1 + 2ˣ = 9, so x = 3, and the ratio −log₂ 3 is below −1.

``check`` finds x by adding terms and looks at the partial sums of the second series."""
from math import log2

PARAMS = {'s': 9}
ANSWER = '4'
VARIANTS = [{'s': 1 + 2 ** 1.5}]


def solve(s=9):
    x = log2(s - 1)
    return '4' if abs(log2(x)) >= 1 else 'ไม่มี'          # the options that give a sum are all for x = 3


def check(s=9):
    lo, hi = -5.0, 10.0
    for _ in range(60):
        x = (lo + hi) / 2
        r = 2 ** x / (1 + 2 ** x)
        t, total = 1.0, 0.0
        for _ in range(4000):
            total, t = total + t, t * r
            if total > 2 * s:
                break
        lo, hi = (x, hi) if total < s else (lo, x)
    k, part, sums = log2(lo), 0.0, []
    for n in range(1, 400):
        part += -(-k) ** n
        sums.append(part)
    if abs(sums[-1] - sums[-2]) > 1:
        return '4'
    a = log2(3)
    return ', '.join(str(i) for i, v in enumerate((1 / (1 + a), a / (1 - a), a / (1 + a)), 1) if abs(sums[-1] - v) < 1e-3) or 'ไม่มี'
