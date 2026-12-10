"""ข้อ 17.2 — in Z_n[x] (n = 4), (x² + x + a)² = x⁴ + 2x³ + (1 + 2a)x² + 2ax + a² must equal x⁴ + 2x³ + x²: 2a ≡ 0 and a² ≡ 0, so a = 0 or 2.

The answer is the tuple of solutions a. ``solve`` uses those coefficient conditions; ``check`` multiplies the polynomials out for
every a.
"""

PARAMS = {"n": 4}
ANSWER = (0, 2)
VARIANTS = [{"n": 2}, {"n": 8}, {"n": 6}]


def solve(n=4):
    return tuple(a for a in range(n) if 2 * a % n == 0 and a * a % n == 0)


def check(n=4):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, u in enumerate(f):
            for j, v in enumerate(g):
                out[i + j] = (out[i + j] + u * v) % n
        return out

    return tuple(a for a in range(n) if mul([a, 1, 1], [a, 1, 1]) == [0, 0, 1 % n, 2 % n, 1 % n])
