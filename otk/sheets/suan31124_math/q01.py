"""ข้อ 1 — the belts' cycles (turns plus rest) are 156, 255 and 450 s, so they restart together after ค.ร.น. = 198,900 s.

The answer is the seconds. Each belt is (seconds a turn, turns, rest). ``check`` multiplies prime powers found by trial."""

PARAMS = {'belts': ((18, 8, 12), (24, 10, 15), (36, 12, 18))}
ANSWER = 198900
VARIANTS = [{'belts': ((18, 8, 12), (24, 10, 15))}, {'belts': ((18, 8, 12), (24, 10, 16), (36, 12, 18))}, {'belts': ((10, 3, 6), (12, 2, 12))}]


def solve(belts=((18, 8, 12), (24, 10, 15), (36, 12, 18))):
    import math
    return math.lcm(*(t * n + r for t, n, r in belts))


def check(belts=((18, 8, 12), (24, 10, 15), (36, 12, 18))):
    cyc = [t * n + r for t, n, r in belts]
    pw = {}
    for c in cyc:
        p = 2
        while c > 1:
            e = 0
            while c % p == 0:
                c //= p
                e += 1
            if e:
                pw[p] = max(pw.get(p, 0), e)
            p += 1
    v = 1
    for p, e in pw.items():
        v *= p ** e
    return v
