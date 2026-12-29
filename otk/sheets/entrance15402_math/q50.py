"""ข้อ 50 — The first curve lies further left and is lower and wider: x̄₁ < x̄₂ and s₁ > s₂. (1 is true as well but says less.)

``check`` builds two normal curves with these features."""
from math import exp, pi, sqrt

PARAMS = {'first': (4, 2), 'second': (6, 1.2)}  # the mean and the spread
ANSWER = '5'
VARIANTS = [{'first': (6, 2), 'second': (4, 1.2)}]


def solve(first=(4, 2), second=(6, 1.2)):
    a, b = first[0] < second[0], first[1] < second[1]
    return {(True, True): '2', (False, True): '3', (False, False): '4', (True, False): '5'}[a, b]


def check(first=(4, 2), second=(6, 1.2)):
    X = [k / 100 for k in range(-500, 1500)]

    def peak(m, s):
        return max((exp(-((x - m) / s) ** 2 / 2) / (s * sqrt(2 * pi)), x) for x in X)
    (h, m), (g, n) = peak(*first), peak(*second)
    return {(True, True): '5', (True, False): '2', (False, True): '4', (False, False): '3'}[m < n, h < g]
