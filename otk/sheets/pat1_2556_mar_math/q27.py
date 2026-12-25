"""ข้อ 27 — with A = log y/log x, xᴬ = y. The key takes the exponents apart: x − 2ᴬ = 0 and yᴬ = 256. With x = 2ᴬ, y = 2^(A²) and
yᴬ = 2^(A³) = 2⁸, so A = 2, x = 4, y = 16: 20.

One equation in two positive numbers does not fix x + y (x = y ≈ 78.46 also fits), so the solver adds the condition that the
exponent of 5 is 0. The right side is 2^E, E = 256 as printed. ``check`` finds x by bisection under the same condition."""
import math

PARAMS = {'E': 256}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'E': 2}, {'E': 2 ** 27}, {'E': 16}]


def solve(E):
    A = round(math.log2(E) ** (1 / 3), 12)
    return 2 ** A + 2 ** (A * A)


def check(E):
    # x = 2ᴬ, so A = log₂ x and y = xᴬ
    def left(x):                                         # log₂ of yᴬ
        A = math.log(x) / math.log(2)
        return A * A * math.log2(x)
    lo, hi = 1.0, 1000.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) < math.log2(E) else (lo, x)
    y = lo ** math.log2(lo)
    A = math.log(y) / math.log(lo)
    assert abs(lo - 2 ** A) < 1e-6
    return lo + y
