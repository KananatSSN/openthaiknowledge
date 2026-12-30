"""ข้อ 7 — σ(43 · 47) = 44 · 48 = 2⁶ · 3 · 11, which has 7 · 2 · 2 = 28 divisors.

``check`` adds and counts divisors directly; n is the 2021."""
PARAMS = {'n': 2021}
ANSWER = 28
VARIANTS = [{'n': 2563}]


def solve(n=2021):
    def factors(v):
        out, p = {}, 2
        while v > 1:
            while v % p == 0:
                out[p] = out.get(p, 0) + 1
                v //= p
            p += 1
        return out
    s = 1
    for p, e in factors(n).items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    t = 1
    for e in factors(s).values():
        t *= e + 1
    return t


def check(n=2021):
    k = sum(d for d in range(1, n + 1) if n % d == 0)
    return sum(k % d == 0 for d in range(1, k + 1))

