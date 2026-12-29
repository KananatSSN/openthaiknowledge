"""ข้อ 4 — f(t) = t − 2 for t > 1 and t for t < 1; f(3) = 1 and f(1 − 4) = −3.

``check`` goes back to the x in f(1 − x)."""
PARAMS = {'t': 3}                               # (−2) ∗ f(t)
ANSWER = '1'
VARIANTS = [{'t': 5}, {'t': 11}]
_O = ((-4, -2), (-2, 2), (2, 4), (4, 6))


def _pick(v):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < v and (v <= b if i < 4 else v < b))


def solve(t=3):
    def f(u):
        return u - 2 if u > 1 else u if u < 1 else 0
    return _pick(f(f(t) - 4))


def check(t=3):
    def f(u):
        x = 1 - u
        return -1 - x if x < 0 else 0 if x == 0 else 1 - x

    def star(x, y):
        return f(y - x ** 2)
    return _pick(star(-2, f(t)))
