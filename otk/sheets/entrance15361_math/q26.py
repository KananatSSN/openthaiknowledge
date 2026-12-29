"""ข้อ 26 — f(g(x)) = x − 1 wherever g exists, continuous at 0; f′(u) = −1/u² and g′(v) = −1/(v − 1)².

``check`` compares values close to the point and takes small difference quotients."""
PARAMS = {'x0': 0, 'u': -0.5, 'v': 0.5}
ANSWER = 'ก, ข'
VARIANTS = [{'x0': 1}, {'v': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(x0=0, u=-0.5, v=0.5):
    return _label(x0 != 1, u * u == (v - 1) ** 2)


def check(x0=0, u=-0.5, v=0.5):
    def f(x):
        return 1 / x if x else 1

    def g(x):
        return 1 / (x - 1)
    try:
        first = all(abs(f(g(x0 + h)) - f(g(x0))) < 1e-5 for h in (1e-6, -1e-6))
    except ZeroDivisionError:
        first = False
    h = 1e-6
    return _label(first, abs((f(u + h) - f(u - h)) - (g(v + h) - g(v - h))) / (2 * h) < 1e-4)
