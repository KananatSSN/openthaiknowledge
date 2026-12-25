"""ข้อ 13 — u = x/(x − 1) gives x = u/(u − 1), f(u) = 1 − 1/u, and f(sec² θ) = 1 − cos² θ = sin² θ: choice 1.

``arg`` names what stands in f. The answer lists the choices that agree. ``check`` finds x for each u by the rule."""
import math

PARAMS = {'arg': 'sec2'}
ANSWER = (1,)
VARIANTS = [{'arg': 'cosec2'}, {'arg': 'cos2'}, {'arg': '1/(1 - tan2)'}]


def solve(arg):
    # 1/u is cos², sin², sec² or 1 − tan²
    return {'sec2': (1,), 'cosec2': (2,), 'cos2': (), '1/(1 - tan2)': (3,)}[arg]


def check(arg):
    good = [True] * 4
    for t in (0.3, 0.6, 1.2):
        s, c = math.sin(t) ** 2, math.cos(t) ** 2
        u = {'sec2': 1 / c, 'cosec2': 1 / s, 'cos2': c, '1/(1 - tan2)': 1 / (1 - s / c)}[arg]
        x = u / (u - 1)
        assert abs(x / (x - 1) - u) < 1e-9
        good = [g and abs(1 / x - v) < 1e-9 for g, v in zip(good, (s, c, s / c, c / s))]
    return tuple(i for i, g in enumerate(good, 1) if g)
