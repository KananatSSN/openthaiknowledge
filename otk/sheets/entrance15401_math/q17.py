"""ข้อ 17 — y′ = −1/(2x²) + 3/2 and y = 1/(2x) + 3x/2 + 2.

``check`` tests the options: the point, the slope and the second differences."""
PARAMS = {'m': 1}                               # the slope at (−1, 0)
ANSWER = '1'
VARIANTS = [{'m': 0}]
_O = ((1.5, 2), (0.5, -1), (1.5, -2), (0.5, 1))


def solve(m=1):
    a = m + 0.5
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (a, 0.5 + a)) or '5'


def check(m=1):
    e, ok = 1e-3, []
    for i, (a, b) in enumerate(_O, 1):
        def f(x, a=a, b=b):
            return 1 / (2 * x) + a * x + b
        if abs(f(-1)) < 1e-9 and abs((f(-1 + e) - f(-1 - e)) / (2 * e) - m) < 1e-5 \
                and all(abs((f(x + e) - 2 * f(x) + f(x - e)) / e ** 2 - 1 / x ** 3) < 1e-4 for x in (-2, -1, 1.5)):
            ok.append(str(i))
    return ', '.join(ok) or '5'
