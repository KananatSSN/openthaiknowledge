"""ข้อ 17 — πr²(h + k)/3 − h³ = (πr²h + πr²k − 3h³)/3.

``check`` compares the options for several sizes; half = True takes only half of the cube away."""
from math import pi

PARAMS = {'cylinder': False}
ANSWER = '(πr²h + πr²k − 3h³)/3'
VARIANTS = [{'cylinder': True}]


def solve(cylinder=False):
    return 'πr²h + πr²k − h³' if cylinder else '(πr²h + πr²k − 3h³)/3'


def check(cylinder=False):
    options = {'(πr²h + πr²k − 3h²)/2': lambda h, k, r: (pi * r * r * (h + k) - 3 * h * h) / 2,
               'πr²h + πr²k − h³': lambda h, k, r: pi * r * r * (h + k) - h ** 3,
               '(πr²h + πr²k − 3h³)/3': lambda h, k, r: (pi * r * r * (h + k) - 3 * h ** 3) / 3,
               'πr² + πr²k − h²': lambda h, k, r: pi * r * r * (1 + k) - h * h,
               '(πr²h + πr²k − 3h³)/4': lambda h, k, r: (pi * r * r * (h + k) - 3 * h ** 3) / 4}
    good = []
    for name, f in options.items():
        ok = True
        for h, k, r in ((1.5, 2, 4), (2, 3, 5), (1, 0.7, 3)):
            n = 20000                                      # discs of the solid
            body = sum(pi * (r if cylinder else r * (j + 0.5) / n) ** 2 for j in range(n)) * (h + k) / n
            ok = ok and abs(f(h, k, r) - (body - h ** 3)) < 1e-4
        if ok:
            good.append(name)
    return ', '.join(good)
