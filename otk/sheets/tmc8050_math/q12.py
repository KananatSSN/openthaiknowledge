"""ข้อ 12 — a₁₃ = S₁₃ − S₁₂ = 25 + 56 · 25 = 1425, which has no 3.

``check`` builds the sequence from its first terms; q is the factor of n²."""
PARAMS = {'q': 56}
ANSWER = '3'
VARIANTS = [{'q': 57}]


def solve(q=56):
    return ', '.join(d for d in '12345' if d not in str(25 + q * (2 * 13 - 1)))


def check(q=56):
    first, second = 25 + q, (50 + 4 * q) - (25 + q)
    term = first
    for _ in range(12):
        term += second - first
    return ', '.join(d for d in '12345' if d not in str(term))
