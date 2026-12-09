"""ข้อ 11 — 2565 = 3³·5·19; 3A = 2B + 3 with A prime and B > A a factor: A = 19, B = 27, A + B = 46.

The answer is A + B. ``check`` tries every pair of factors."""

PARAMS = {'n': 2565}
ANSWER = 46
VARIANTS = [{'n': 17955}, {'n': 135}, {'n': 945}]
NOTE = 'Variants have a single pair.'


def solve(n=2565):
    out = set()
    for A in range(2, n + 1):
        if n % A == 0 and all(A % q for q in range(2, A)) and (3 * A - 3) % 2 == 0:
            B = (3 * A - 3) // 2
            if B > A and n % B == 0:
                out.add(A + B)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(n=2565):
    fac = [d for d in range(1, n + 1) if n % d == 0]
    isprime = lambda p: p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
    out = {A + B for A in fac for B in fac if A < B and isprime(A) and 3 * A == 2 * B + 3}
    return out.pop() if len(out) == 1 else tuple(sorted(out))
