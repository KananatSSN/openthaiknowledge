"""ข้อ 13 — gcd(n, n + 2) divides 2. Odd n would need n(n + 2) = 180 (no integer n); even n needs n(n + 2)/2 = 180,
n = 18: m = 20, lcm(18, 20) = 180, mn = 360.

m = n + d, lcm = L. ``check`` tries every n."""
import math

PARAMS = {'d': 2, 'L': 180}
ANSWER = 360
VARIANTS = [{'L': 12}, {'d': 1, 'L': 30}, {'d': 3, 'L': 18}]


def solve(d=2, L=180):
    found = set()
    for g in range(1, d + 1):
        if d % g:
            continue
        target = g * L                        # n(n + d) = gcd · lcm
        n = math.isqrt(target)
        for c in range(max(1, n - d - 1), n + 2):
            if c * (c + d) == target and math.gcd(c, c + d) == g:
                found.add(target)
    return found.pop() if len(found) == 1 else None


def check(d=2, L=180):
    prods = {n * (n + d) for n in range(1, L + 1) if n * (n + d) // math.gcd(n, n + d) == L}
    return prods.pop() if len(prods) == 1 else None
