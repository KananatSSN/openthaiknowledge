"""ข้อ 19 — ((a + b)/2)² ≥ ab for all a and b, so the logarithm must turn the order round: 0 < x < 1.

``m`` is the 2 below a + b and ``sign`` the ≤. The answer says whether all 0 < x < 1 and all x > 1 fit. ``check`` tries sample numbers."""
import math

PARAMS = {'m': 2, 'sign': '<='}
ANSWER = (True, False)
VARIANTS = [{'sign': '>='}, {'m': 3}, {'m': 1, 'sign': '>='}]


def solve(m, sign):
    if m > 2:
        return False, False                               # a = b and a far from b pull different ways
    return sign == '<=', sign == '>='


def check(m, sign):
    def fits(x):
        for a in (0.01, 0.5, 1, 2, 7, 300):
            for b in (0.02, 0.5, 1, 3, 7, 90):
                gap = 2 * math.log((a + b) / m, x) - math.log(a, x) - math.log(b, x)
                if (gap > 1e-9) if sign == '<=' else (gap < -1e-9):
                    return False
        return True
    return all(fits(x) for x in (0.1, 0.5, 0.9)), all(fits(x) for x in (1.1, 2, 10))
