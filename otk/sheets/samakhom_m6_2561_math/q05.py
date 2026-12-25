"""ข้อ 5 — f(x) = (x² − 1)·(a value near 1), so the limit of f is 0; the value f(1) itself can be anything. Choice 3.

``e`` = 1 is the power of x² − 1. The answer lists the choices that must hold. ``check`` tests four functions."""
PARAMS = {'e': 1}
ANSWER = (3,)
VARIANTS = [{'e': 2}, {'e': 0}, {'e': -1}]


def solve(e):
    return (3,) if e > 0 else () if e == 0 else (4,)


def check(e):
    good = [True] * 4
    for at_one in (0, 5):
        for extra in (0, 3):
            f = lambda x: (x * x - 1) ** e * (1 + extra * abs(x - 1))
            L, R = f(1 - 1e-7), f(1 + 1e-7)
            assert abs(R / ((1 + 1e-7) ** 2 - 1) ** e - 1) < 1e-5
            exists = abs(L - R) < 1e-3 and abs(L) < 1000
            good[0] &= at_one == 0
            good[1] &= exists and abs(L - at_one) < 1e-3
            good[2] &= exists and abs(L) < 1e-3
            good[3] &= not exists
    return tuple(i for i, v in enumerate(good, 1) if v)
