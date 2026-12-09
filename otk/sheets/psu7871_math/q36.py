"""ข้อ 36 — d ≠ 0 (it is non-real), so 0 is not a root; dz³ + cz² + bz + a has roots 1/rᵢ, real; its conjugate-coefficient version has
roots 1/r̄ᵢ = 1/rᵢ, real. With |coefficients| it can fail: roots −1, 1, 2 give 2z³ + z² + 2z + 1 = (2z + 1)(z² + 1). Option 2.

The answer is the option. ``alpha`` is the non-real factor in front. ``solve`` uses the reciprocal-root argument and checks the
counterexample exactly; ``check`` tries many root triples numerically."""

PARAMS = {'alpha': (1, 1)}
ANSWER = 2
VARIANTS = [{'alpha': (2, -1)}, {'alpha': (0, 1)}, {'alpha': (-3, 2)}]


def solve(alpha=(1, 1)):
    # ก, ข: reciprocal roots stay real (no root is 0 since d ≠ 0)
    # ค: roots −1, 1, 2 -> coefficients 1, −2, −1, 2; |·| reversed: 2z³ + z² + 2z + 1
    c3, c2, c1, c0 = 2, 1, 2, 1
    disc = 18 * c3 * c2 * c1 * c0 - 4 * c2 ** 3 * c0 + c2 ** 2 * c1 ** 2 - 4 * c3 * c1 ** 3 - 27 * c3 ** 2 * c0 ** 2
    st = (True, True, not disc < 0)
    table = {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4, (False, False, False): 5}
    return table.get(st)


def check(alpha=(1, 1)):
    import numpy as np
    from itertools import combinations
    al = complex(*alpha)
    st = [True, True, True]
    real3 = lambda co: all(abs(r.imag) < 1e-6 for r in np.roots(co))
    vals = [-3, -2, -1, 1, 2, 3]
    for r in combinations(vals, 3):
        a, b, c, d = (al * v for v in np.poly(r))
        st[0] &= real3([d, c, b, a])
        st[1] &= real3([d.conjugate(), c.conjugate(), b.conjugate(), a.conjugate()])
        st[2] &= real3([abs(d), abs(c), abs(b), abs(a)])
    table = {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4, (False, False, False): 5}
    return table.get(tuple(st))
