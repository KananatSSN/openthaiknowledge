"""ข้อ 2 — 1 + 2 + 4 + 7 + 14 = 28. The answer is the option number.

``check`` uses the sum of divisors from the prime factors; o lists the options."""
PARAMS = {'o': (8, 16, 20, 28, 36)}
ANSWER = 4
VARIANTS = [{'o': (28, 16, 20, 8, 36)}]


def solve(o=(8, 16, 20, 28, 36)):
    return next(k for k, n in enumerate(o, 1) if sum(d for d in range(1, n) if n % d == 0) == n)


def check(o=(8, 16, 20, 28, 36)):
    ok = []
    for k, n in enumerate(o, 1):
        total, rest, p = 1, n, 2
        while rest > 1:
            part = 1
            while rest % p == 0:
                rest //= p
                part = part * p + 1
            total *= part
            p += 1
        if total == 2 * n:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

