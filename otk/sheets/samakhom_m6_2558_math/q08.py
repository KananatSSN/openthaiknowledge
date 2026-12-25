"""ข้อ 8 — multiplying gives zw + 2 + 1/(zw) = 3i, so t = −2 + 3i, and t³ − 3t = 52: choice 3.

``p`` and ``q`` are the two right sides. The answer lists the powers that give a positive whole number. ``check`` finds z and w."""
import cmath
import math

PARAMS = {'p': complex(math.sqrt(2), 1), 'q': complex(1, math.sqrt(2))}
ANSWER = (3,)
VARIANTS = [{'p': 1, 'q': complex(2, math.sqrt(2))}, {'p': 1, 'q': 1}, {'p': 1, 'q': 2 + math.sqrt(3)}]


def whole(v):
    v = complex(v)
    return abs(v.imag) < 1e-7 and round(v.real) > 0 and abs(v.real - round(v.real)) < 1e-7


def solve(p, q):
    t = p * q - 2
    s = [2, t]
    for _ in range(3):
        s.append(t * s[-1] - s[-2])
    return tuple(k for k in range(1, 5) if whole(s[k]))


def check(p, q):
    t = p * q - 2
    u = (t + cmath.sqrt(t * t - 4)) / 2
    z = p * u / (u + 1)
    w = u / z
    assert abs(z + 1 / w - p) < 1e-9 and abs(1 / z + w - q) < 1e-9
    return tuple(k for k in range(1, 5) if whole((z * w) ** k + (z * w) ** -k))
