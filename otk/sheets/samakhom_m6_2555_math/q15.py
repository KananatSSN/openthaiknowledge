"""ข้อ 15 — cos² A + cos² B + cos² C = 1 − 2 cos A cos B cos C ≥ 1, so one cosine is 0 or negative: not an acute triangle.

``sign`` is the ≥. The answer lists the kinds that cannot occur (acute, right, obtuse, isosceles). ``check`` tries all angles in 5° steps."""
import math

PARAMS = {'sign': '>='}
ANSWER = (1,)
VARIANTS = [{'sign': '>'}, {'sign': '<='}, {'sign': '<'}]


def solve(sign):
    # the difference has the sign of −cos A cos B cos C
    allowed = {'>=': (2, 3), '>': (3,), '<=': (1, 2), '<': (1,)}[sign]
    return tuple(i for i in (1, 2, 3) if i not in allowed)


def check(sign):
    seen = set()
    for a in range(5, 175, 5):
        for b in range(5, 180 - a, 5):
            c = 180 - a - b
            cs = lambda d: math.cos(math.radians(d))
            v = cs(a) ** 2 + cs(b) ** 2 - math.sin(math.radians(c)) ** 2
            v = 0 if abs(v) < 1e-9 else v
            if {'>=': v >= 0, '>': v > 0, '<=': v <= 0, '<': v < 0}[sign]:
                top = max(a, b, c)
                seen.add(1 if top < 90 else 2 if top == 90 else 3)
                if len({a, b, c}) < 3:
                    seen.add(4)
    return tuple(i for i in (1, 2, 3, 4) if i not in seen)
