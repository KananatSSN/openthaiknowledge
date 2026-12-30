"""ข้อ 3 — Only the last one is negative: −32 − 15625.

``check`` computes the five values; p is the exponent 6."""
PARAMS = {'p': 6}
ANSWER = (5,)
VARIANTS = [{'p': 7}]


def solve(p=6):
    # (−2)⁵ is the smaller first part; the smallest second part is −5^p or, for odd p, (−5)^p
    return (5,) if p % 2 == 0 else (1, 5)


def check(p=6):
    values = ((-2) ** 5 + (-5) ** p, 2 ** 5 + (-5) ** p, (-2) ** 5 + 5 ** p, 2 ** 5 + 5 ** p, (-2) ** 5 - 5 ** p)
    return tuple(k for k, v in enumerate(values, 1) if v == min(values))

