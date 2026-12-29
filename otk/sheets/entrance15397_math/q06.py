"""ข้อ 6 — Two squares adding to 1 are each at most 1; the lines and the hyperbola run off to infinity.

``check`` follows each curve with a = 2 and b = 3."""
PARAMS = {'n': 2}                               # the power in options 3 and 4
ANSWER = '4'
VARIANTS = [{'n': 3}]


def solve(n=2):
    return '4' if n % 2 == 0 else 'ไม่มี'


def check(n=2):
    a, b = 2, 3

    def root(t):                                # the real y/b with (y/b)ⁿ = t
        return [t ** (1 / n)] if t >= 0 else [-(-t) ** (1 / n)] if n % 2 else []
    curves = (lambda x: [b * (1 - x / a)], lambda x: [b * (x / a - 1)],
              lambda x: [b * y for y in root((x / a) ** n - 1)], lambda x: [b * y for y in root(1 - (x / a) ** n)])
    X = [k / 8 for k in range(-80, 81)]
    return ', '.join(str(i) for i, f in enumerate(curves, 1)
                     if all(abs(x) <= a and abs(y) <= b + 1e-9 for x in X for y in f(x))) or 'ไม่มี'
