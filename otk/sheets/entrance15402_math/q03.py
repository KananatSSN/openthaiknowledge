"""ข้อ 3 — The operation is commutative, so x Δ (y Δ z) = (z Δ y) Δ x. −1 Δ 0 = −1 is not positive, and a = 0 gives x Δ 0 = x.

``check`` tests small whole numbers."""
PARAMS = {'q': 1}                               # 3xy + (x + qy)
ANSWER = '3'
VARIANTS = [{'q': -1}]


def solve(q=1):
    return '3' if q == 1 else '5'               # x Δ 0 = x for every q


def check(q=1):
    def f(x, y):
        return 3 * x * y + x + q * y
    R = range(-4, 5)
    t = (all(f(x, y) > 0 for x in R for y in R), all(f(x, y) != f(y, x) for x in R for y in R),
         all(f(x, f(y, z)) == f(f(z, y), x) for x in R for y in R for z in R), not any(all(f(x, a) == x for x in R) for a in R))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
