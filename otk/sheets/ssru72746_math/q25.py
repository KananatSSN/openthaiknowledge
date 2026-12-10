"""ข้อ 17.2 — in Z₅[x], (x² + a)² + x³ = x⁴ + x³ + 2ax² + a² must equal x⁴ + x³ + mx² + t (m = 1, t = 4): 2a = 1, a² = 4, so a = 3.

The answer is a. ``solve`` uses 2⁻¹ = 3 in Z₅; ``check`` tries every a by multiplying the polynomials out.
"""

PARAMS = {"m": 1, "t": 4}
ANSWER = 3
VARIANTS = [{"m": 2, "t": 1}, {"m": 4, "t": 4}, {"m": 0, "t": 0}]


def solve(m=1, t=4):
    a = 3 * m % 5
    return a if a * a % 5 == t else None


def check(m=1, t=4):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, u in enumerate(f):
            for j, v in enumerate(g):
                out[i + j] = (out[i + j] + u * v) % 5
        return out

    found = []
    for a in range(5):
        lhs = mul([a, 0, 1], [a, 0, 1])
        lhs[3] = (lhs[3] + 1) % 5
        if lhs == [t % 5, 0, m % 5, 1, 1]:
            found.append(a)
    return found[0] if len(found) == 1 else None
