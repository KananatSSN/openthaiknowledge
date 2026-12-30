"""ข้อ 16 — 2 of the 20 pupils: 1/10.

``check`` draws from the list; n is the 20."""
PARAMS = {'n': 20}
ANSWER = 0.1
TOL = 1e-09
VARIANTS = [{'n': 40}]


def solve(n=20):
    return 2 / n


def check(n=20):
    pupils = list(range(n))
    return sum(p in (0, 1) for p in pupils) / len(pupils)

