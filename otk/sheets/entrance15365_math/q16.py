"""ข้อ 16 — g(x) = f(x + 2): ก g(2x − 2) = f(2x); ข g⁻¹(f(x)) = x − 2, which rises.

``check`` tries it with f(x) = x³ and f(x) = 5 − x."""
PARAMS = {'k': 2, 'sign': 1}                    # f⁻¹(g(x)) = sign·x + k
ANSWER = 'ก, ข'
VARIANTS = [{'k': 3}, {'sign': -1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(k=2, sign=1):
    # g(2(x − 1)) = f(sign(2x − 2) + k)
    return _label(sign == 1 and k == 2, sign > 0)


def check(k=2, sign=1):
    xs = [i / 4 for i in range(-40, 41)]
    first = second = True
    for f in (lambda t: t ** 3, lambda t: 5 - t):
        def g(t, f=f):
            return f(sign * t + k)
        first = first and all(f(2 * x) == g(2 * (x - 1)) for x in xs)
        undo = {g(t): t for t in (i / 4 for i in range(-400, 401))}
        ys = [undo[f(x)] for x in xs]
        second = second and all(p < q for p, q in zip(ys, ys[1:]))
    return _label(first, second)
