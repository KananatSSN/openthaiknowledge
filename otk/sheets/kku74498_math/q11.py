"""ข้อ 11 — x³ − 2x² + 3x − 2 = (x − 1)(x² − x + 2), and x² − x + 2 has roots (1 ± i√7)/2, so the full factorisation is
(x − 1)(x − (1 + i√7)/2)(x − (1 − i√7)/2).

The answer is the quadratic factor's coefficients after taking out x − 1 (its roots are item 23). ``solve`` divides synthetically;
``check`` finds the factor by multiplying back.
"""

PARAMS = {"coef": (1, -2, 3, -2)}
ANSWER = (1, -1, 2)
VARIANTS = [{"coef": (1, -3, 7, -5)}, {"coef": (1, 0, 1, -2)}, {"coef": (2, -1, 1, -2)}]


def _div1(coef):
    a, b, c, d = coef
    q = [a, b + a, c + b + a]
    return q if q[2] + d == 0 else None


def solve(coef=(1, -2, 3, -2)):
    q = _div1(coef)
    return tuple(q) if q else None


def check(coef=(1, -2, 3, -2)):
    a = coef[0]
    for b in range(-20, 21):
        for c in range(-20, 21):
            prod = (a, b - a, c - b, -c)               # (x − 1)(ax² + bx + c)
            if prod == tuple(coef):
                return (a, b, c)
    return None
