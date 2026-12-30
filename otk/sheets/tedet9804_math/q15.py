"""ข้อ 15 — An odd sum needs the prime 2.

``check`` tries all pairs of primes; s is the sum 133."""
PARAMS = {'s': 133}
ANSWER = 262
VARIANTS = [{'s': 45}]


def solve(s=133):
    assert s % 2
    return 2 * (s - 2)


def check(s=133):
    prime = [p for p in range(2, s) if all(p % d for d in range(2, p))]
    out = {p * q for p in prime for q in prime if p + q == s}
    return out.pop() if len(out) == 1 else None

