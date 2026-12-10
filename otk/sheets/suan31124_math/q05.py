"""ข้อ 5 — 2ᵃ3ᵇ with (a + 1)(b + 1) = 8 and both primes present: 2³ × 3 = 24 or 2 × 3³ = 54, whose ค.ร.น. is 216 and ห.ร.ม. 6.

The answer is the ห.ร.ม. ``check`` tries every pair."""

PARAMS = {'lcm_': 216, 'k': 8}
ANSWER = 6
VARIANTS = [{'lcm_': 432, 'k': 10}, {'lcm_': 72, 'k': 6}, {'lcm_': 1296, 'k': 10}]


def solve(lcm_=216, k=8):
    import math
    cands = [2 ** a * 3 ** b for a in range(1, 12) for b in range(1, 12) if (a + 1) * (b + 1) == k]
    out = {math.gcd(x, y) for x in cands for y in cands if x != y and math.lcm(x, y) == lcm_}
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(lcm_=216, k=8):
    import math
    nd = lambda n: sum(1 for d in range(1, n + 1) if n % d == 0)
    good = [n for n in range(2, lcm_ + 1) if lcm_ % n == 0 and n % 6 == 0 and nd(n) == k]
    out = {math.gcd(x, y) for x in good for y in good if x < y and math.lcm(x, y) == lcm_}
    return out.pop() if len(out) == 1 else tuple(sorted(out))
