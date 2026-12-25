"""ข้อ 17 — the steps 2b − 2a − 2, b − a + 1 and 2a are equal: a = 2, b = 5. The sequence is 5, 9, 13, 17, …, and a₁₀₀₀ = 5 + 999·4 = 4001.

1000 is ``n``. ``check`` tries a and b in halves."""
from fractions import Fraction

PARAMS = {'n': 1000}
ANSWER = 4001
VARIANTS = [{'n': 1}, {'n': 5}, {'n': 2554}]


def solve(n):
    a = 2                                                 # b = 2a + 1 and b = 3a − 1
    return 2 * a + 1 + (n - 1) * 2 * a


def check(n):
    out = []
    for p in range(-40, 41):
        for q in range(-40, 41):
            a, b = Fraction(p, 2), Fraction(q, 2)
            t = (2 * a + 1, 2 * b - 1, 3 * b - a, a + 3 * b)
            if t[1] - t[0] == t[2] - t[1] == t[3] - t[2]:
                out.append(t[0] + (n - 1) * (t[1] - t[0]))
    return out[0] if len(out) == 1 else None
