"""ข้อ 33 — sin C = ((√3 − 1)/√2) sin(135° − C) gives C = 30°, A = 105°: cos² 30° + cos² 45° + cos² 30° = 2.

``B`` is in degrees and ``ratio`` is c/a. ``check`` finds C by bisection."""
import math

PARAMS = {'B': 45, 'ratio': (math.sqrt(3) - 1) / math.sqrt(2)}
ANSWER = 2
VARIANTS = [{'B': 30, 'ratio': 1 / math.sqrt(3)}, {'ratio': 0.3}, {'B': 20, 'ratio': 0.5}]


def solve(B, ratio):
    b = math.radians(B)
    C = math.atan2(ratio * math.sin(b), 1 - ratio * math.cos(b))
    A = math.pi - b - C
    return math.cos(A - b - C) ** 2 + math.cos(b) ** 2 + math.cos(C) ** 2


def check(B, ratio):
    lo, hi = 0.0, 90.0 - B                               # A is more than 90°
    size = lambda deg: math.sin(math.radians(deg))
    for _ in range(100):
        C = (lo + hi) / 2
        lo, hi = (C, hi) if size(C) / size(180 - B - C) < ratio else (lo, C)
    A = 180 - B - lo
    return sum(math.cos(math.radians(v)) ** 2 for v in (A - B - lo, B, lo))
