"""ข้อ 2.2 (digest 12) — ∫ (x − 1)/∛(x + c) (c = 1) dx = (3/5)(x + c)^{2/3}(x − 1 − 3(c + 1)/2) = (3/5)(x − 4)(x + 1)^{2/3} + C.

The answer is the coefficients on ((x + c)^{5/3}, (x + c)^{2/3}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""


from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 1.0}
VARIANTS = [{"c": 2.0}, {"c": 0.0}, {"c": 5.0}]
TOL = 1e-7


def solve(c=1.0):
    return (3 / 5, -3 * (c + 1) / 2)


def check(c=1.0):
    return fit(lambda x: (x - 1) / (x + c) ** (1 / 3), [lambda x: (x + c) ** (5 / 3), lambda x: (x + c) ** (2 / 3)], 0.5, [0.5 + (3.0 - 0.5) * i / 12 for i in range(1, 13)])


ANSWER = solve()
