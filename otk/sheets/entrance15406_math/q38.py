"""ข้อ 38 — a₉ + a₁₀ = a₁₀₉ gives 90p + 20q = 0, and p + q = 7/3: p = −2/3, q = 3.

``check`` puts the options in."""
from fractions import Fraction as F

PARAMS = {'a1': F(7, 6), 'far': 109}
ANSWER = '4'
VARIANTS = [{'a1': F(10, 3), 'far': 24}]
_O = ((F(2, 3), 6), (F(2, 3), 3), (F(-2, 3), 6), (F(-2, 3), 3))


def solve(a1=F(7, 6), far=109):
    s = 2 * a1                                  # q = s − p
    c = F(9, 10) + F(10, 11) - F(far, far + 1)  # c·p + d·q = 0
    d = F(1, 10) + F(1, 11) - F(1, far + 1)
    p = -d * s / (c - d)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (p, s - p)) or '5'


def check(a1=F(7, 6), far=109):
    ok = []
    for i, (p, q) in enumerate(_O, 1):
        a = [F(n * p + q, n + 1) for n in range(1, far + 1)]
        if a[0] == a1 and sum(a[:10]) - sum(a[:8]) == a[-1]:
            ok.append(str(i))
    return ', '.join(ok) or '5'
