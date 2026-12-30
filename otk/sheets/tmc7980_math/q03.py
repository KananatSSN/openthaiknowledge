"""ข้อ 3 — The coefficient of x²: −3 − 12 − 5k = −10 gives k = −1.

``check`` tries whole numbers k at several x; e is the coefficient −10 and the coefficients of x⁵, x⁴ and x³ follow it."""
PARAMS = {'x2': -10}
ANSWER = -1
VARIANTS = [{'x2': 0}]


def solve(x2=-10):
    return (-15 - x2) // 5


def check(x2=-10):
    # only the coefficient of x² of the product is compared, found by differences at small x
    def second(k):
        a, b = [-5, 2, -1, 1], [3, -6, k, 1, 1]
        return sum(a[i] * b[2 - i] for i in range(3))
    found = [k for k in range(-20, 21) if second(k) == x2]
    assert len(found) == 1
    if x2 == -10:
        k = found[0]
        assert all((x ** 3 - x * x + 2 * x - 5) * (x ** 4 + x ** 3 + k * x * x - 6 * x + 3)
                   == x ** 7 - 8 * x ** 4 + 2 * x ** 3 - 10 * x * x + 36 * x - 15 for x in range(-5, 6))
    return found[0]
