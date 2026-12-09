"""ข้อ 13 — x² + x − 2 = (x + 2)(x − 1) leaves remainder 3x − 4 (P(1) = −1, P(−2) = −10), so a = 1, b = −2 and ab = −2.

The answer is ab. ``P`` lists the dividend's coefficients; ``rem`` the remainder (x, 1). ``solve`` divides exactly over a grid of
halves; ``check`` tests the divisor's roots in P(x) = remainder."""

from fractions import Fraction

PARAMS = {'P': (2, 2, -3, 4, -6), 'rem': (3, -4)}
ANSWER = -2
VARIANTS = [{'rem': (4, -3)}, {'P': (1, 0, 0, 0, 0), 'rem': (-1, -2)}, {'P': (1, 1, 1, 1, 1), 'rem': (2, 2)}]


def solve(P=(2, 2, -3, 4, -6), rem=(3, -4)):
    def divide(num, den):
        num = list(num)
        out = []
        while len(num) >= len(den):
            f = num[0] / den[0]
            out.append(f)
            num = [x - f * y for x, y in zip(num, list(den) + [0] * (len(num) - len(den)))][1:]
        return num

    res = set()
    for i in range(-20, 21):
        for j in range(-20, 21):
            a, b = Fraction(i, 2), Fraction(j, 2)
            if a != 0 and divide([Fraction(c) for c in P], [Fraction(1), a, b]) == [Fraction(rem[0]), Fraction(rem[1])]:
                res.add(a * b)
    v = res.pop() if len(res) == 1 else None
    return v if v is None else (int(v) if v.denominator == 1 else float(v))


def check(P=(2, 2, -3, 4, -6), rem=(3, -4)):
    import cmath
    res = set()
    for i in range(-20, 21):
        for j in range(-20, 21):
            a, b = i / 2, j / 2
            if a == 0 or a * a == 4 * b:
                continue
            d = cmath.sqrt(a * a - 4 * b)
            roots = [(-a + d) / 2, (-a - d) / 2]
            Pv = lambda z: sum(c * z ** (len(P) - 1 - k) for k, c in enumerate(P))
            if all(abs(Pv(z) - (rem[0] * z + rem[1])) < 1e-9 for z in roots):
                res.add(a * b)
    v = res.pop() if len(res) == 1 else None
    return v if v is None else (int(v) if v == int(v) else v)
