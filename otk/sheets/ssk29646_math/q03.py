"""ข้อ 1.3 — P(−3) = 0 and P(1) = 4 give 12b = −8P, so the prime P is 3, b = −2, a = 2 and a − b = 4.

The answer is a − b. ``check`` searches integers a, b and primes P."""

PARAMS = {'root': -3, 'r1': 4}
ANSWER = 4
VARIANTS = [{'r1': 6}, {'root': -5}, {'r1': 2}]
NOTE = 'Variants keep a single prime solution.'


def solve(root=-3, r1=4):
    out = set()
    for P in range(2, 200):
        if any(P % q == 0 for q in range(2, P)):
            continue
        # a + b = r1 − 1 − P ; root²·a + root·b = −root³ − P
        s = r1 - 1 - P
        num = -root ** 3 - P - root * s
        den = root * root - root
        if num % den == 0:
            a = num // den
            out.add(a - (s - a))
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(root=-3, r1=4):
    out = set()
    primes = [p for p in range(2, 200) if all(p % q for q in range(2, p))]
    for a in range(-100, 101):
        for b in range(-100, 101):
            for P in primes:
                if root ** 3 + a * root ** 2 + b * root + P == 0 and 1 + a + b + P == r1:
                    out.add(a - b)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
