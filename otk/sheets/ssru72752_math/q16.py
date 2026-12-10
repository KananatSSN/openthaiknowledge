"""ข้อ 10.1 — in Z₃[x], (x² + x + a)³ = x⁶ + x³ + a³ (the Frobenius map), and a³ = a: so a = t for x⁶ + x³ + t (t = 1).

The answer is a, or "none" when the x³ coefficient s is not 1. ``check`` cubes the polynomial for every a.
"""

PARAMS = {"t": 1, "s": 1}
ANSWER = 1
VARIANTS = [{"t": 0}, {"t": 2}, {"s": 2}]


def solve(t=1, s=1):
    return t % 3 if s % 3 == 1 else "none"


def check(t=1, s=1):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, u in enumerate(f):
            for j, v in enumerate(g):
                out[i + j] = (out[i + j] + u * v) % 3
        return out

    target = [t % 3, 0, 0, s % 3, 0, 0, 1]
    found = [a for a in range(3) if mul(mul([a, 1, 1], [a, 1, 1]), [a, 1, 1]) == target]
    return found[0] if len(found) == 1 else "none"
