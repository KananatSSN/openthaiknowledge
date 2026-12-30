"""ข้อ 23 — (x − i)(x − t)(x − m)(x − c) = (x − 2)(x − 5)(x − 6)(x − 3) − 1, so Y = {2, 3, 5, 6} and X = {−2, −3, −5, −6}: 32.

``check`` finds the four roots and solves both equations by bisection; r is the root 6 of the equation."""
PARAMS = {'r': 6}
ANSWER = 32
VARIANTS = [{'r': 7}]


def solve(r=6):
    return 2 * (2 + 5 + r + 3)


def check(r=6):
    def zeros(f):
        found, xs = [], [k / 64 + 0.001 for k in range(-640, 641)]
        for a, b in zip(xs, xs[1:]):
            if f(a) * f(b) < 0:
                up = f(b) > 0
                for _ in range(80):
                    x = (a + b) / 2
                    a, b = (a, x) if (f(x) > 0) == up else (x, b)
                found.append(a)
        return found
    i, t, m, c = zeros(lambda x: (x - 2) * (x - 5) * (x - r) * (x - 3) - 1)
    Y = zeros(lambda x: (x - i) * (x - t) * (x - m) * (x - c) + 1)
    X = zeros(lambda x: (x + i) * (x + t) * (x + m) * (x + c) + 1)
    assert len(X) == len(Y) == 4
    return round(sum(abs(v) for v in X + Y), 6)
