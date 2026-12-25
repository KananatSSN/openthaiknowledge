"""ข้อ 5 — sin θ < 1 and tan θ < 1 < cot θ, so B < A < 1; cot θ > 1 and sin θ < cos θ, so 1 < C < D.

``deg`` is any angle; the paper has 0° < θ < 45°. The answer is the order from small to large. ``check`` compares logarithms."""
import math

PARAMS = {'deg': 30}
ANSWER = 'BACD'
VARIANTS = [{'deg': 60}, {'deg': 5}, {'deg': 80}]


def solve(deg):
    if deg < 45:
        return 'BACD'
    # tan θ > 1 > cot θ: A < B < 1; cot θ < 1 with cos θ < sin θ: C < D < 1; the two pairs have to be compared
    t = math.radians(deg)
    s, k = math.sin(t), 1 / math.tan(t)
    values = {'A': s ** (1 / k), 'B': s ** k, 'C': k ** s, 'D': k ** math.cos(t)}
    return ''.join(sorted(values, key=values.get))


def check(deg):
    t = math.radians(deg)
    a, b = math.log(math.sin(t)), math.log(math.cos(t)) - math.log(math.sin(t))
    logs = {'D': math.cos(t) * b, 'C': math.sin(t) * b, 'B': a * math.cos(t) / math.sin(t), 'A': a * math.sin(t) / math.cos(t)}
    return ''.join(n for v, n in sorted((v, n) for n, v in logs.items()))
