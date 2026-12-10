"""ข้อ 13 — lcm(30b, 330) = 2310 = 2 · 3 · 5 · 7 · 11 needs b = 7: n = 210 and n + b = 217.

The answer is n + b. ``check`` tries every prime b."""

PARAMS = {'base': 30, 'm': 330, 'L': 2310}
ANSWER = 217
VARIANTS = [{'L': 4290}, {'L': 330}, {'base': 6, 'm': 66, 'L': 858}]


def solve(base=30, m=330, L=2310):
    from math import gcd
    out = []
    for b in range(2, L + 1):
        if L % b == 0 and all(b % q for q in range(2, int(b ** 0.5) + 1)):
            n = base * b
            if n * m // gcd(n, m) == L:
                out.append(n + b)
    return out[0] if len(out) == 1 else (tuple(out) if out else None)


def check(base=30, m=330, L=2310):
    from math import lcm
    out = [base * b + b for b in range(2, 1000) if all(b % q for q in range(2, b)) and lcm(base * b, m) == L]
    return out[0] if len(out) == 1 else (tuple(out) if out else None)
