"""ข้อ 13 — log aₙ has common difference log r, aₙ² has ratio r², and Σ 1/aₙ has ratio 1/r > 1, so ก and ข hold.

``check`` works on the first terms and on the size of the reciprocal terms."""
import math

PARAMS = {'a1': 3, 'r': 0.5}
ANSWER = 'ก, ข'
VARIANTS = [{'r': 0.9}, {'a1': 40, 'r': 0.25}, {'r': 2}]


def solve(a1=3, r=0.5):
    truth = {'ก': a1 > 0 and r > 0, 'ข': r != 0, 'ค': abs(1 / r) < 1}
    return ', '.join(k for k, t in truth.items() if t)


def check(a1=3, r=0.5):
    a = [a1 * r ** i for i in range(200)]
    logs = [math.log10(x) for x in a[:20]]
    steps = [q - p for p, q in zip(logs, logs[1:])]
    ratios = [(q * q) / (p * p) for p, q in zip(a[:20], a[1:20])]
    truth = {'ก': max(steps) - min(steps) < 1e-9, 'ข': max(ratios) - min(ratios) < 1e-9,
             'ค': 1 / a[-1] < 1e-9}              # terms must tend to 0
    return ', '.join(k for k, t in truth.items() if t)
