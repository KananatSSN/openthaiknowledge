"""ข้อ 14 — for a > 0, b = a/(a + 2) < 1 and 1/b > 1: logs and powers to base b reverse order, to base 1/b keep it. Only
log_((a+2)/a)((a+3)/a) < log_((a+2)/a)((a+4)/a) holds (option 2).

The answer is the true option. ``solve`` applies the monotonicity rules; ``check`` evaluates at the given a.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = 2
VARIANTS = [{"a": 0.5}, {"a": 3.0}, {"a": 10.0}]


def _pick(claims):
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(a=1.0):
    small = a / (a + 2) < 1                       # base of 1 and 3
    x3, x4, e2, e3 = (a + 3) / a, (a + 4) / a, (a + 2) / a, (a + 3) / a
    inc = lambda u, v, increasing: (u < v) if increasing else (u > v)
    return _pick({1: inc(x3, x4, not small), 2: inc(x3, x4, small), 3: inc(e2, e3, not small), 4: not inc(e2, e3, small) and e2 != e3})


def check(a=1.0):
    b, B = a / (a + 2), (a + 2) / a
    return _pick({1: math.log((a + 3) / a, b) < math.log((a + 4) / a, b), 2: math.log((a + 3) / a, B) < math.log((a + 4) / a, B),
                  3: b ** ((a + 2) / a) < b ** ((a + 3) / a), 4: B ** ((a + 2) / a) > B ** ((a + 3) / a)})
