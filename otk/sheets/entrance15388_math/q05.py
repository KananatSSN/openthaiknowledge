"""ข้อ 5 — the range of r⁻¹ is the domain of r: x² ≥ 2x.

``check`` looks for a y at many numbers x."""
PARAMS = {'k': 2}                               # y ≥ kx
ANSWER = '3'
VARIANTS = [{'k': 4}]


def solve(k=2):
    return {2: '3', 4: '4'}[k]                  # x ≤ 0 or x ≥ k


def check(k=2):
    xs = [i / 4 for i in range(-24, 25)]
    ys = [i / 16 for i in range(-640, 640)]
    dom = {x for x in xs if any(k * x <= y <= x * x for y in ys)}
    said = (lambda x: 0 <= x <= 2, lambda x: 0 <= x <= 4, lambda x: x <= 0 or x >= 2, lambda x: x <= 0 or x >= 4)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {x for x in xs if s(x)} == dom)
