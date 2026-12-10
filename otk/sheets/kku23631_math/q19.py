"""ข้อ 19 — AB : BC = 17 : 16 with perimeter 150: sides 51, 51, 48; height √(51² − 24²) = 45, area 1080.

The answer is the area. ``solve`` uses the height; ``check`` Heron's formula."""

PARAMS = {'ratio': (17, 16), 'perim': 150}
ANSWER = 1080.0
VARIANTS = [{'perim': 100}, {'ratio': (5, 6), 'perim': 48}, {'ratio': (13, 10), 'perim': 108}]
TOL = 1e-9


def solve(ratio=(17, 16), perim=150):
    k = perim / (2 * ratio[0] + ratio[1])
    a, b = ratio[0] * k, ratio[1] * k
    return b * (a * a - b * b / 4) ** 0.5 / 2


def check(ratio=(17, 16), perim=150):
    k = perim / (2 * ratio[0] + ratio[1])
    a, b = ratio[0] * k, ratio[1] * k
    s = perim / 2
    return (s * (s - a) * (s - a) * (s - b)) ** 0.5
