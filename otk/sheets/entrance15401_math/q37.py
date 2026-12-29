"""ข้อ 37 — The terms are (1 − √x)/(1 − x), 1/(1 − x), (1 + √x)/(1 − x), …: arithmetic, with the sum n[2 + (n − 3)√x]/(2(1 − x)).

``check`` adds terms and tests the options."""
from math import sqrt

PARAMS = {'shift': 2}                           # the nth term has 1 + (n − shift)√x
ANSWER = '1'
VARIANTS = [{'shift': 1}]


def solve(shift=2):
    return '1' if shift == 2 else 'ไม่มี'


def check(shift=2):
    opts = (lambda n, r: n * (2 + (n - 3) * r) / (2 * (1 - r * r)),
            lambda n, r: (1 - (1 - r) ** n) / (r * (1 + r) * (1 - r) ** (n - 1)),
            lambda n, r: n * (2 + r * r) / (2 * (1 - r ** 4)), lambda n, r: n / (1 - r * r),
            lambda n, r: (n - r if n <= 2 else n) / (1 - r * r))
    ok = []
    for i, f in enumerate(opts, 1):
        good = True
        for x in (0.2, 0.5, 3):
            r = sqrt(x)
            t = [(1 + (k - shift) * r) / (1 - x) for k in range(1, 9)]
            if shift == 2:                      # as printed
                t[0], t[2] = 1 / (1 + r), 1 / (1 - r)
            good = good and all(abs(sum(t[:n]) - f(n, r)) < 1e-9 for n in range(1, 9))
        if good:
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
