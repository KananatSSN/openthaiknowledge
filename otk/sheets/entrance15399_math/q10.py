"""ข้อ 10 — (x − 3)²/4 − (y − 1)²/9 = 1, so the ellipse is (x − 3)²/4 + (y − 1)²/9 = 1.

``check`` tests the four ends of the axes in the options."""
PARAMS = {'f': 41}                              # the constant of the hyperbola
ANSWER = '4'
VARIANTS = [{'f': -67}]
_O = ((9, 4, 54, 8, 49), (4, 9, -24, -18, 9), (4, 9, 24, 18, 9), (9, 4, -54, -8, 49))


def solve(f=41):
    s = 81 - 4 - f                              # 9(x − 3)² + 4(y − 1)² = s
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (9, 4, -54, -8, 85 - s)) or 'ไม่มี'


def check(f=41):
    a = max(k / 8 for k in range(200) if 9 * (3 + k / 8) ** 2 - 4 - 54 * (3 + k / 8) + 8 + f <= 0)      # vertices on y = 1
    b = 1.5 * a                                 # the asymptotes have slopes ±3/2
    P = ((3 + a, 1), (3 - a, 1), (3, 1 + b), (3, 1 - b))
    return ', '.join(str(i) for i, (p, q, d, e, g) in enumerate(_O, 1) if all(abs(p * x * x + q * y * y + d * x + e * y + g) < 1e-9 for x, y in P)) or 'ไม่มี'
