"""X is 40.0% of X2Z, so Z=3X in mass; X is then 1/7 = 14.3% of XZ2."""


def solve(percent=40.0):
    z_over_x = 2 * (100 - percent) / percent
    return 100 / (1 + 2 * z_over_x)


def check(percent=40.0):
    # Fix X=1, find Z by bisection on the X2Z percentage, then evaluate XZ2.
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        z = (lo * hi) ** 0.5
        if 2 / (2 + z) * 100 > percent:
            lo = z
        else:
            hi = z
    z = (lo * hi) ** 0.5
    return 1 / (1 + 2 * z) * 100


PARAMS = {"percent": 40.0}
VARIANTS = [{"percent": 50.0}, {"percent": 60.0}, {"percent": 30.0}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
