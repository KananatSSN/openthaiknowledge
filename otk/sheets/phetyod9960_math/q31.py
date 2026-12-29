"""ข้อ 31 — S = sin(2548θ)/(2 sin θ) = 1/2 with θ = π/2549, so log₂ 512 = 9.

``check`` adds the cosines."""
from math import cos, log, pi

PARAMS = {'m': 1024}
ANSWER = 9
VARIANTS = [{'m': 2048}]


def solve(m=1024):
    return (m // 2).bit_length() - 1


def check(m=1024):
    S = sum(cos(k * pi / 2549) for k in range(1, 2548, 2))
    return log(m * S) / log(1 / S)
