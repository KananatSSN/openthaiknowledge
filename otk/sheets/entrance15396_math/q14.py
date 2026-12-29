"""ข้อ 14 — (x − 6)² + y² = 4x² gives 3x² + 12x − y² = 36: signs differ, a hyperbola.

``check`` reads the x² and y² terms off the condition."""
PARAMS = {'k': 2}                               # k times the distance to the Y axis
ANSWER = '4'
VARIANTS = [{'k': 0.5}]


def solve(k=2):
    return '4' if k > 1 else '3'


def check(k=2):
    def f(x, y):
        return (x - 6) ** 2 + y * y - k * k * x * x
    a = (f(1, 0) + f(-1, 0)) / 2 - f(0, 0)
    c = (f(0, 1) + f(0, -1)) / 2 - f(0, 0)
    return '4' if a * c < 0 else '2' if a == c else '3' if a * c > 0 else None
