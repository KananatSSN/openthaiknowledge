"""ข้อ 25 — F(5) − F(1) = 4.5 − 0.5 = 4, so F(1) = 3.5 and F(4) = 3.5 + 4.5 = 8.

``check`` integrates the graph numerically; s is F(1) + F(5)."""
PARAMS = {'s': 11}
ANSWER = 8
VARIANTS = [{'s': 5}]


def solve(s=11):
    return (s - 4) / 2 + 3 * 3 / 2


def check(s=11):
    points = ((0, 0), (1, 3), (5, -1), (7, 0))

    def f(x):
        for (a, u), (b, v) in zip(points, points[1:]):
            if a <= x <= b:
                return u + (v - u) * (x - a) / (b - a)

    def area(a, b, n=1000):
        return sum(f(a + (b - a) * (k + 0.5) / n) for k in range(n)) * (b - a) / n
    first = (s - area(1, 5)) / 2
    return round(first + area(1, 4), 9)
