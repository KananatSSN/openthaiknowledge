"""ข้อ 33 — with real a, b, c the third factor is x − 1 − i, so f = (x² − 2x + 2)(x + 2) and f(3) = 5·5 = 25.

3 is ``r``. ``check`` tries whole a, b, c and divides by x − r."""
PARAMS = {'r': 3}
ANSWER = 25
VARIANTS = [{'r': 0}, {'r': 1}, {'r': -3}]


def solve(r):
    return ((r - 1) ** 2 + 1) * (r + 2)


def check(r):
    z = 1 - 1j
    for a in range(-10, 11):
        for b in range(-10, 11):
            c = 8 - 4 * a + 2 * b                         # f(−2) = 0
            if abs(z ** 3 + a * z * z + b * z + c) < 1e-9:
                rest = 1
                for v in (a, b, c):
                    rest = rest * r + v
                return rest
    return None
