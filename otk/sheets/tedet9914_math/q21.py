"""ข้อ 21 — 4 + 4ab = 0, so ab = −1: the hyperbola in the second and fourth quadrants. The answer is the option number.

``check`` tests points of the graphs; s is the sign before b."""
PARAMS = {'s': -1}
ANSWER = 1
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return 1 if s == -1 else 2


def check(s=-1):
    graphs = (lambda a: -1 / a, lambda a: 1 / a, lambda a: a, lambda a: -a, lambda a: 1)
    ok = [k for k, g in enumerate(graphs, 1) if all(abs(4 - 4 * a * s * g(a)) < 1e-9 for a in (-2, -0.5, 0.25, 3))]
    return ok[0] if len(ok) == 1 else None

