"""ข้อ 3 — 5⁹ ends in 5, 2²⁴³ in 8 and 3²⁵ in 3, together 16: the units digit is 6.

``check`` computes the numbers; the exponents are the parameter."""
PARAMS = {'e': (3 ** 2, 3 ** 5, 5 ** 2)}
ANSWER = 6
VARIANTS = [{'e': (9, 244, 25)}]


def solve(e=(3 ** 2, 3 ** 5, 5 ** 2)):
    return (5 + (6, 2, 4, 8)[e[1] % 4] + (1, 3, 9, 7)[e[2] % 4]) % 10


def check(e=(3 ** 2, 3 ** 5, 5 ** 2)):
    return int(str(5 ** e[0] + 2 ** e[1] + 3 ** e[2])[-1])

