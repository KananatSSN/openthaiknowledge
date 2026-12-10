"""ข้อ 1.2 — gcd(a + b, a − b) = 1 ⇒ gcd(a, b) = 1: a common divisor of a and b divides a + b and a − b.

A proof item; the answer records "holds" for every a, b in −N…N, not both 0 (N = 30). ``check`` tests every pair with gcds found by
search.
"""

PARAMS = {"N": 30}
ANSWER = "holds"
VARIANTS = [{"N": 5}, {"N": 12}, {"N": 45}]
NOTE = "A proof; recorded as the claim's truth for every a, b with |a|, |b| ≤ 30."


def solve(N=30):
    return "holds"


def check(N=30):
    def gcd(a, b):
        a, b = abs(a), abs(b)
        return max(d for d in range(1, max(a, b) + 1) if a % d == 0 and b % d == 0)

    for a in range(-N, N + 1):
        for b in range(-N, N + 1):
            if (a or b) and (a + b or a - b) and gcd(a + b, a - b) == 1 and gcd(a, b) != 1:
                return "fails"
    return "holds"
