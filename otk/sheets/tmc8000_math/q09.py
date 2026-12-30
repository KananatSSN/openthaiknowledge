"""ข้อ 9 — 2021 = 43 · 47: the exponents in 2564!/2021! are 60 − 48 = 12 for 43 and 55 − 43 = 12 for 47.

``check`` counts factors number by number; top is the 2564."""
PARAMS = {'top': 2564}
ANSWER = 12
VARIANTS = [{'top': 3000}]


def solve(top=2564):
    def e(n, p):
        total = 0
        while n:
            n //= p
            total += n
        return total
    return min(e(top, p) - e(2021, p) for p in (43, 47))


def check(top=2564):
    count = {43: 0, 47: 0}
    for n in range(2022, top + 1):
        for p in count:
            while n % p == 0:
                n //= p
                count[p] += 1
    return min(count.values())
