"""ข้อ 36 — เวกเตอร์ที่ตั้งฉากกับ r(t) = cos(πt) i − tan⁻¹(π) j − sin(πt) k: only sin(πt) i + cos(πt) k (option 3) has
zero dot product for every t. ``solve`` expands r • s by hand as coefficients of (sin cos, constant, cos); ``check``
samples t.
"""

import math

PARAMS = {"ts": (0.1, 0.45, 1.3)}
ANSWER = (3,)
VARIANTS = [{"ts": (0.7,)}, {"ts": (-0.3, 2.2)}, {"ts": (0.05, 0.9, 1.6)}]
A = math.atan(math.pi)
B = 1 / (1 + math.pi ** 2)


def _r(t):
    return (math.cos(math.pi * t), -A, -math.sin(math.pi * t))


def _options(t):
    s, c = math.sin(math.pi * t), math.cos(math.pi * t)
    return {1: (s, -B, -c), 2: (s, -B, c), 3: (s, 0.0, c), 4: (s, c, 0.0), 5: (math.pi * s, -math.pi * c, 0.0)}


# r • s as (coefficient of sin·cos, constant, coefficient of cos), worked by hand
EXPANSION = {1: (2.0, A * B, 0.0), 2: (0.0, A * B, 0.0), 3: (0.0, 0.0, 0.0), 4: (1.0, 0.0, -A), 5: (math.pi, 0.0, math.pi * A)}


def solve(ts=(0.1, 0.45, 1.3)):
    return tuple(k for k, coeffs in EXPANSION.items() if all(c == 0 for c in coeffs))


def check(ts=(0.1, 0.45, 1.3)):
    return tuple(k for k in range(1, 6) if all(abs(sum(a * b for a, b in zip(_r(t), _options(t)[k]))) < 1e-12 for t in ts))
