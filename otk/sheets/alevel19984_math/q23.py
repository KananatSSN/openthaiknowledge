"""ข้อ 23 — f(x) = F′(2x − 4), so ∫₂³ f(x) dx = [F(2x − 4)/2] = (F(2) − F(0))/2 = 5.

``check`` puts a cubic through the four given values and integrates by Simpson's rule."""

PARAMS = {'F': (10, 14.5, 20, 26.5)}
ANSWER = 5
VARIANTS = [{'F': (0, 1, 8, 27)}, {'F': (3, 5, 4, 1)}, {'F': (-2, 0, 7, 9)}]


def solve(F=(10, 14.5, 20, 26.5)):
    return (F[2] - F[0]) / 2


def check(F=(10, 14.5, 20, 26.5)):
    def curve(t):                                # Lagrange through t = 0, 1, 2, 3
        total = 0
        for i, y in enumerate(F):
            for j in range(4):
                if j != i:
                    y *= (t - j) / (i - j)
            total += y
        return total

    def slope(t):                                # exact for a cubic after one Richardson step
        d = [(curve(t + h) - curve(t - h)) / (2 * h) for h in (0.5, 0.25)]
        return (4 * d[1] - d[0]) / 3
    y = [slope(2 * (2 + i / 10) - 4) for i in range(11)]
    return (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2])) / 30
