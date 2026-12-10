"""ข้อ 6 — slant heights √(24² + 10²) = 26 over the 36 sides and √(24² + 18²) = 30 over the 20 sides: 936 + 600 = 1536.

The answer is the lateral area. ``check`` uses Heron's formula on each face from the apex's edge lengths."""

PARAMS = {'w': 20, 'ln': 36, 'h': 24}
ANSWER = 1536
VARIANTS = [{'h': 32}, {'w': 14}, {'w': 10, 'ln': 18, 'h': 12}]
TOL = 1e-6


def solve(w=20, ln=36, h=24):
    import math
    s1, s2 = math.hypot(h, w / 2), math.hypot(h, ln / 2)
    v = ln * s1 + w * s2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(w=20, ln=36, h=24):
    import math
    e = math.sqrt(h * h + (w / 2) ** 2 + (ln / 2) ** 2)
    def heron(a, b, c):
        s = (a + b + c) / 2
        return math.sqrt(s * (s - a) * (s - b) * (s - c))
    v = 2 * heron(e, e, ln) + 2 * heron(e, e, w)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
