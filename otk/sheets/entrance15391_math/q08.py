"""ข้อ 8 — y = 0 breaks 1, y < 0 breaks 2, √((−1)²) = 1 breaks 4 (and n = 0 has no root); 3 is a law of roots.

``check`` hunts for counterexamples."""
PARAMS = {'positive': False}                    # x, y, z all positive
ANSWER = '3'
VARIANTS = [{'positive': True}]


def solve(positive=False):
    return '1, 2, 3' if positive else '3'


def check(positive=False):
    V = [1, 2, 3, 0.5] if positive else [-2, -1, 0, 1, 2, 0.5]
    one = all(y != 0 for y in V)
    two = all(x > z for x in V for y in V for z in V if x * y > z * y)
    three = all(abs(x ** (1 / n) * y ** (1 / n) - (x * y) ** (1 / n)) < 1e-9
                for x in V for y in V for n in range(1, 8) if x > 0 and y > 0)

    def root(x, n):
        if n == 0 or (x == 0 and n < 0):
            return None
        p = x ** n
        return p ** (1 / n) if p >= 0 else -((-p) ** (1 / n))
    four = all(root(x, n) is not None and abs(root(x, n) - x) < 1e-9 for x in V for n in range(-4, 5))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if t)
