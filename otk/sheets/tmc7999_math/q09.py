"""ข้อ 9 — 2021 = 43 · 47: 2564! contains 43 to the power 59 + 1 = 60 and 47 to the power 54 + 1 = 55, so k = 55.

``check`` counts factors number by number; top is the 2564."""
PARAMS = {'top': 2564}
ANSWER = 55
VARIANTS = [{'top': 3000}]


def solve(top=2564):
    def e(n, p):
        total = 0
        while n:
            n //= p
            total += n
        return total
    return min(e(top, p) for p in (43, 47))


def check(top=2564):
    count = {43: 0, 47: 0}
    for n in range(1, top + 1):
        for p in count:
            while n % p == 0:
                n //= p
                count[p] += 1
    return min(count.values())

