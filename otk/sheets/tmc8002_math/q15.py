"""ข้อ 15 — The sum is 2/|cos θ|, and cos(−5π/7) < 0, so it is −2 sec θ.

``check`` compares the options in value; k is the numerator in θ = −kπ/7."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 5}
ANSWER = '−2 sec θ'
VARIANTS = [{'k': 2}]


def solve(k=5):
    return '−2 sec θ' if 3.5 < k < 10.5 else '2 sec θ'


def check(k=5):
    t = -k * pi / 7
    v = sqrt((1 - sin(t)) / (1 + sin(t))) + sqrt((1 + sin(t)) / (1 - sin(t)))
    options = {'2 sec θ': 2 / cos(t), '−sec(θ/2)': -1 / cos(t / 2), '2 sec(θ/2)': 2 / cos(t / 2), '−2 sec(θ/2)': -2 / cos(t / 2),
               '−2 sec θ': -2 / cos(t)}
    return ', '.join(n for n, w in options.items() if abs(w - v) < 1e-9)
