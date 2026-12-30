"""ข้อ 19 — N = 2555 + 2554 + … + 1 = 2555 · 1278 = 2 · 3² · 5 · 7 · 71 · 73, six primes.

``check`` adds the terms and factors the sum; top is the 2555."""
PARAMS = {'top': 2555}
ANSWER = 6
VARIANTS = [{'top': 15}]


def solve(top=2555):
    primes = set()
    for n in (top, top + 1):
        p = 2
        while n > 1:
            if n % p == 0:
                primes.add(p)
                n //= p
            else:
                p += 1
    if (top * (top + 1) // 2) % 2:
        primes.discard(2)
    return len(primes)


def check(top=2555):
    n = 1 + sum(a * a - (a - 1) ** 2 for a in range(3, top + 1, 2))
    return sum(n % p == 0 and all(p % d for d in range(2, int(p ** 0.5) + 1)) for p in range(2, top + 2))

