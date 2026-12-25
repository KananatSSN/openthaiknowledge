"""ข้อ 11 — log₂₇ x³ = log₃ x = t, t² − t = 6, t = 3 or −2: {27, 1/9}. Choice 1 is 9x² − 244x + 27 = 0, the same set. The others are {3, 27},
{−1, 9} and {1/9, 1/81}.

The equation is t² − ``m``t = ``c``. The answer lists the choices with the same set. ``check`` tests −1 and the powers of 3 in the
printed equations."""
import math

PARAMS = {'m': 1, 'c': 6}
ANSWER = (1,)
VARIANTS = [{'m': 4, 'c': -3}, {'m': -6, 'c': -8}, {'c': 2}]


def solve(m, c):
    r = math.sqrt(m * m + 4 * c)
    mine = {(m + r) / 2, (m - r) / 2}
    # the choices as powers of 3; −1 is no power
    sets = ({3, -2}, {3, 1}, {2, None}, {-2, -4})
    return tuple(i for i, s in enumerate(sets, 1) if s == mine)


def check(m, c):
    near = lambda u, v: abs(u - v) < 1e-7

    def one(x):
        v = 9 * x * x - 244 * x + 29
        if v <= 0:
            return False
        v = math.log(v) / 3 / math.log(2)
        if v <= 0:
            return False
        v = -math.log(v, 3)
        return v > 0 and near(math.log(v), 0)

    def two(x):
        q = x * x - 14 * x + 41
        return x > -1 and q > 0 and near(2 * math.log2(x + 1) - math.log2(q), 1)

    def three(x):
        q = x * x - 8 * x - 5
        return 0 <= q < 1000 and near(3 ** (1 + math.sqrt(q)) + 3 ** (2 - math.sqrt(q)), 28)

    def four(x):
        return x > 0 and not near(3 * x, 1) and near(math.log(3) / math.log(3 * x) + math.log(3 * x, 27) + 4 / 3, 0)
    X = [-1.0] + [3.0 ** n for n in range(-7, 8)]
    mine = [x for x in X if x > 0 and near(math.log(x, 3) ** 2 - m * math.log(x ** 3, 27), c)]
    return tuple(i for i, f in enumerate((one, two, three, four), 1) if [x for x in X if f(x)] == mine)
