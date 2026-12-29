"""ข้อ 2 — p divides (980 − p)³ only when it divides 980 = 2² · 5 · 7².

``check`` tests every prime up to 980."""
PARAMS = {'n': 980}
ANSWER = 14
VARIANTS = [{'n': 90}, {'n': 66}]


def solve(n=980):
    out, d = 0, 2
    while n > 1:
        if n % d == 0:
            out += d
            while n % d == 0:
                n //= d
        d += 1
    return out


def check(n=980):
    return sum(p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1)) and (n - p) ** 3 % p == 0)
