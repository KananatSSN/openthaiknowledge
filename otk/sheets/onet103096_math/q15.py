"""ข้อ 15 — Between the crossing points, x from 1 to 4, the graph of f is below that of g: (1, 4).

The answer is the pair of ends. ``check`` uses two parabolas through the points."""

PARAMS = {'P': (1, 3), 'Q': (4, 5)}
ANSWER = (1, 4)
VARIANTS = [{'P': (2, 3)}, {'Q': (6, 7)}, {'P': (0, 1), 'Q': (3, 1)}]


def solve(P=(1, 3), Q=(4, 5)):
    return (P[0], Q[0])


def check(P=(1, 3), Q=(4, 5)):
    def line(x):
        return P[1] + (Q[1] - P[1]) * (x - P[0]) / (Q[0] - P[0])

    def f(x):
        return line(x) + (x - P[0]) * (x - Q[0])

    def g(x):
        return line(x) - (x - P[0]) * (x - Q[0])
    below = [k / 100 for k in range(-500, 1500) if f(k / 100) < g(k / 100) - 1e-9]
    return (round(min(below) - 0.01, 9), round(max(below) + 0.01, 9))
