"""ข้อ 3 — A = ห.ร.ม.(247, 143) = 13, B = ค.ร.น.(28, 42, 56) + 1 = 169 and A × B = 13³ has C = 4 factors; B + C = 173 (option 3).

The answer is the true statement. ``check`` tries every candidate and counts divisors directly."""

PARAMS = {'x': (250, 3), 'y': (150, 7), 'divs': (28, 42, 56), 'r': 1}
ANSWER = 3
VARIANTS = [{'r': 5}, {'divs': (28, 42)}, {'y': (163, 7)}]


def solve(x=(250, 3), y=(150, 7), divs=(28, 42, 56), r=1):
    import math
    A = math.gcd(x[0] - x[1], y[0] - y[1])
    B = math.lcm(*divs) + r
    n, p, C = A * B, 2, 1
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        C *= e + 1
        p += 1
    sts = [A + B == 179, A - C == 17, B + C == 173, B - A == 117]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(x=(250, 3), y=(150, 7), divs=(28, 42, 56), r=1):
    A = max(a for a in range(1, max(x[0], y[0])) if x[0] % a == x[1] and y[0] % a == y[1])
    B = next(b for b in range(r + 1, 10 ** 6) if all(b % d == r for d in divs))
    C = sum(1 for d in range(1, A * B + 1) if A * B % d == 0)
    sts = [A + B == 179, A - C == 17, B + C == 173, B - A == 117]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
