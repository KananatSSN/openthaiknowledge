"""ข้อ 24 — a + b = 40 with primes between 10 and 30: 17, 23 or 11, 29. (σ_y)²/3 = 3σ² = 3·79.6 or 3·108.4. The key accepts both.

``check`` works the second data set out."""
PARAMS = {'mean': 17}
ANSWER = '238.8, 325.2'
VARIANTS = [{'mean': 15}]


def solve(mean=17):
    s = 5 * mean - 45
    primes = (11, 13, 17, 19, 23, 29)
    out = {3 * ((25 + 100 + a * a + (s - a) ** 2 + 900) / 5 - mean ** 2) for a in primes if s - a in primes and a < s - a}
    return ', '.join(f'{v:.1f}' for v in sorted(out))


def check(mean=17):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, n))
    out = []
    for a in range(11, 30):
        for b in range(a + 1, 30):
            x = [5, 10, a, b, 30]
            if prime(a) and prime(b) and sum(x) == 5 * mean:
                y = [3 * v - 1 for v in x]
                m = sum(y) / 5
                out.append(sum((v - m) ** 2 for v in y) / 5 / 3)
    return ', '.join(f'{v:.1f}' for v in sorted(out))
