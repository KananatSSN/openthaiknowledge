"""ข้อ 6 — 2ˣ⁺¹(4 + 1)3ˣ⁺¹ = 5 · 6ˣ⁺¹.

``check`` compares values for small a, b and c; t is the base 3."""
PARAMS = {'t': 3}
ANSWER = 8
VARIANTS = [{'t': 5}]


def solve(t=3):
    return 2 * t + 1 + 1


def check(t=3):
    out = [a + b + c for a in range(1, 20) for b in range(1, 5) for c in range(1, 5) if all((2 ** (x + 3) + 2 ** (x + 1)) * t ** (x + 1) == 5 * a ** (b * x + c) for x in range(4))]
    return out[0] if len(out) == 1 else None

