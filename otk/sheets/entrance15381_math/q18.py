"""ข้อ 18 — g(1) = −2 and x³ − 1 = −2 at −1; x³ − 1 = −1 at 0, and g(0) = 1.

``check`` looks inverses up among whole numbers."""
PARAMS = {'at': 1, 'back': -1}
ANSWER = '-1, 1'
VARIANTS = [{'at': 3}, {'back': 7}]


def _g(x):
    return 2 * x + 1 if x <= 0 else x - 3


def solve(at=1, back=-1):
    def cube_root(v):
        return round(abs(v) ** (1 / 3)) * (1 if v >= 0 else -1)
    return f'{cube_root(_g(at) + 1)}, {_g(cube_root(back + 1))}'


def check(at=1, back=-1):
    f = {x: x ** 3 - 1 for x in range(-20, 21)}
    a = next(x for x, y in f.items() if y == _g(at))
    b = next(_g(x) for x, y in f.items() if y == back)
    return f'{a}, {b}'
