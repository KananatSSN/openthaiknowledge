"""ข้อ 16 — At t = 1, θ = 4 − t²: −2 and −2. At t = 3, θ = t² − 4: 6 and 2.

``check`` takes differences."""
PARAMS = {'c': 4}                               # |t² − c|
ANSWER = '3'
VARIANTS = [{'c': 0.5}]
_O = (((-2, 2), (6, 2)), ((2, 2), (6, 2)), ((-2, -2), (6, 2)), ((2, -2), (6, 2)))


def solve(c=4):
    w = tuple((2 * t, 2) if t * t > c else (-2 * t, -2) for t in (1, 3))
    return str(_O.index(w) + 1) if w in _O else '5'


def check(c=4):
    def f(t):
        return abs(t * t - c)
    e = 1e-3
    w = tuple((round((f(t + e) - f(t - e)) / (2 * e), 4), round((f(t + e) - 2 * f(t) + f(t - e)) / e ** 2, 4)) for t in (1, 3))
    return str(_O.index(w) + 1) if w in _O else '5'
