"""ข้อ 94 — ∠ADC = 110°, and AD = DC makes ∠CAD = 35°.

``check`` works with arcs: arc ADC is 140°, cut in half by D."""

PARAMS = {'abc': 70}
ANSWER = 35
VARIANTS = [{'abc': 80}, {'abc': 56}, {'abc': 48}]


def solve(abc=70):
    return (180 - (180 - abc)) / 2


def check(abc=70):
    arc_adc = 2 * abc
    arc_dc = arc_adc / 2
    return arc_dc / 2
