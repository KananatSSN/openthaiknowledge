"""ข้อ 7 — u and v take two numbers: only f(u(a, a)) is given what it needs. g ∘ f ∘ u is a function, not a number.

``check`` tries them with real functions."""
PARAMS = {'pair': False}                        # statement 1 is g(u(f(a), a))
ANSWER = '3'
VARIANTS = [{'pair': True}]


def solve(pair=False):
    return '1, 3' if pair else '3'


def check(pair=False):
    def f(x):
        return x + 1

    def g(x):
        return 2 * x

    def u(x, y):
        return x - y

    def v(x, y):
        return x + 3 * y
    a = 1.5
    symbols = ((lambda: g(u(f(a), a))) if pair else (lambda: g(u(f(a)))), lambda: u(g(v(a))), lambda: f(u(a, a)),
               lambda: lambda x, y: g(f(u(x, y))))
    ok = []
    for i, s in enumerate(symbols, 1):
        try:
            if isinstance(s(), (int, float)):
                ok.append(str(i))
        except TypeError:                       # the wrong number of arguments
            pass
    return ', '.join(ok)
