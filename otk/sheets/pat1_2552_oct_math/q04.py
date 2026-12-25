"""ข้อ 4 — A = {−1, ±3√3} and B = {−1, 4√3, −3√3}, so A ∩ B = {−1, −3√3}, inside [−3√5, −0.9].

``k`` and ``c`` are the 27 and 36. The answer lists the intervals that hold A ∩ B. ``check`` scans the first equation for its roots."""
import math

PARAMS = {'k': 27, 'c': 36}
ANSWER = (1,)
VARIANTS = [{'c': 6}, {'c': 18}, {'k': 12, 'c': 18}]
INTERVALS = ((-3 * math.sqrt(5), -0.9), (-1.1, 0), (0, 3 * math.sqrt(5)), (1, 5 * math.sqrt(3)))


def pick(common):
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if all(a <= x <= b for x in common))


def solve(k, c):
    # (x + 1)(x² − k) and (x + 1)(x² − √3x − c)
    d = math.sqrt(3 + 4 * c)
    B = (-1, (math.sqrt(3) + d) / 2, (math.sqrt(3) - d) / 2)
    return pick([x for x in (-1, math.sqrt(k), -math.sqrt(k)) if any(abs(x - y) < 1e-9 for y in B)])


def check(k, c):
    f = lambda x: x ** 3 + x * x - k * x - k
    g = lambda x: x ** 3 + (1 - math.sqrt(3)) * x * x - (c + math.sqrt(3)) * x - c
    xs = [-10.003 + n / 50 for n in range(1001)]
    common = []
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if f(m) * f(a) > 0 else (a, m)
            common += [a] if abs(g(a)) < 1e-6 else []
    return pick(common)
