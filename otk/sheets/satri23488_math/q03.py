"""ข้อ 3 — A divides 180 and needs 9 (from ค.ร.น. with 20) and 12 (from ห.ร.ม. with 84): A is 36 or 180, 144 apart.

The answer is max − min. ``solve`` scans the divisors of the ค.ร.น.; ``check`` tries every A with Euclid's algorithm."""

PARAMS = {'g': (84, 12), 'lm': (20, 180)}
ANSWER = 144
VARIANTS = [{'lm': (20, 360)}, {'g': (84, 6)}, {'g': (60, 12)}]


def solve(g=(84, 12), lm=(20, 180)):
    import math
    cands = [d for d in range(1, lm[1] + 1) if lm[1] % d == 0 and math.lcm(d, lm[0]) == lm[1] and math.gcd(d, g[0]) == g[1]]
    return max(cands) - min(cands)


def check(g=(84, 12), lm=(20, 180)):
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a
    ok = [A for A in range(1, 4 * lm[1]) if gcd(A, g[0]) == g[1] and A * lm[0] // gcd(A, lm[0]) == lm[1]]
    return max(ok) - min(ok)
