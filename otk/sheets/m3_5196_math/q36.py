"""ข้อ 36 — L = 3w + 5 and Lw = 138 give 3w² + 5w − 138 = 0, so w = 6 and L = 23 (option 4).

The answer is the length for L = pw + q and area A. ``check`` tries w."""

PARAMS = {'p': 3, 'q': 5, 'A': 138}
ANSWER = 23
VARIANTS = [{'A': 100}, {'q': 2, 'A': 56}, {'p': 2, 'q': 3, 'A': 90}]


def solve(p=3, q=5, A=138):
    import math
    w = (-q + math.sqrt(q * q + 4 * p * A)) / (2 * p)
    v = p * w + q
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(p=3, q=5, A=138):
    for w in range(1, 10000):
        if (p * w + q) * w == A:
            return p * w + q
    return None
