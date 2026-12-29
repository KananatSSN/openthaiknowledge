"""ข้อ 6 — f(f(x)) = ³√(a − (a − x³)) = x. x²/x has no value at 0. The identity is its own inverse.

``check`` tests numbers."""
PARAMS = {'n': 3}                               # the nth root of a − xⁿ⁺ᵏ: k = 0 here
ANSWER = '(1), (3)'
VARIANTS = [{'n': 2}]                           # ³√(a − x²)


def solve(n=3):
    return '(1), (3)' if n == 3 else '(3)'


def check(n=3):
    def root(v):
        return abs(v) ** (1 / 3) * (1 if v >= 0 else -1)

    def f(x, a):
        return root(a - x ** n)
    one = True
    for a in (0.5, 2, 9):
        for x in (0.3, 1, 1.7):
            v = x
            for _ in range(4):
                v = f(v, a)
            one = one and abs(v - x) < 1e-9
    X = range(-3, 4)
    f2 = {x: x * x / x for x in X if x != 0}
    two = f2 == {x: x for x in X}
    pairs = {(x, x) for x in X}
    three = {(y, x) for x, y in pairs} == pairs
    return ', '.join(f'({i})' for i, v in enumerate((one, two, three), 1) if v)
