"""ข้อ 1 — the factors of 36 add to 91, the two-digit factors of 225 (15, 25, 45, 75) to 160, and 144 has 15 factors: 266.

The answer is a + b + c. ``check`` lists divisors."""

PARAMS = {'a': 36, 'b': 225, 'c': 144}
ANSWER = 266
VARIANTS = [{'a': 48}, {'b': 180}, {'c': 100}]


def solve(a=36, b=225, c=144):
    def divs(n):
        out = set()
        d = 1
        while d * d <= n:
            if n % d == 0:
                out |= {d, n // d}
            d += 1
        return out
    return sum(divs(a)) + sum(x for x in divs(b) if 10 <= x <= 99) + len(divs(c))


def check(a=36, b=225, c=144):
    dv = lambda n: [d for d in range(1, n + 1) if n % d == 0]
    return sum(dv(a)) + sum(d for d in dv(b) if len(str(d)) == 2) + len(dv(c))
