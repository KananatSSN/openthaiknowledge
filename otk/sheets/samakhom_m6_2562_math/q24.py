"""ข้อ 24 — sin 2u/(2 cos 2u − 1) = (3 tan 3u − tan u)/4, so the sum telescopes to ¾·tan(π/3) = 3√3/4.

``t`` is the first angle 2π/9. ``check`` adds the terms."""
import math

PARAMS = {'t': 2 * math.pi / 9}
ANSWER = 3 * math.sqrt(3) / 4
VARIANTS = [{'t': 0.5}, {'t': 0.3}, {'t': 0.9}]


def solve(t):
    return 3 * math.tan(1.5 * t) / 4


def check(t):
    total, k = 0, 1
    for _ in range(30):
        total += math.sin(t) / (2 * math.cos(t) - 1) / k
        t, k = t / 3, 3 * k
    return total
