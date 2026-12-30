"""ข้อ 11 — The common divisors are the divisors of 16.

``check`` counts the common divisors of two such numbers; g is the 16."""
PARAMS = {'g': 16}
ANSWER = 5
VARIANTS = [{'g': 12}]


def solve(g=16):
    return sum(g % d == 0 for d in range(1, g + 1))


def check(g=16):
    a, b = 5 * g, 7 * g
    return len({d for d in range(1, a + 1) if a % d == 0} & {d for d in range(1, b + 1) if b % d == 0})

