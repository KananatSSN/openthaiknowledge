"""ข้อ 25 — sixth powers: A⁶ = 7³·5 = 1715, B⁶ = 5³·7 = 875, C⁶ = 5²·7 = 175, D⁶ = 7²·5 = 245. A > B > D > C.

7 and 5 are ``p`` and ``q``. The answer is the order of the names, greatest first. ``check`` uses decimals."""
PARAMS = {'p': 7, 'q': 5}
ANSWER = 'ABDC'
VARIANTS = [{'p': 5, 'q': 7}, {'p': 2, 'q': 11}, {'p': 10, 'q': 3}]


def solve(p, q):
    sixth = {'A': p ** 3 * q, 'B': q ** 3 * p, 'C': q ** 2 * p, 'D': p ** 2 * q}
    return ''.join(sorted(sixth, key=sixth.get, reverse=True))


def check(p, q):
    value = {'A': (p * q ** (1 / 3)) ** 0.5, 'B': (q * p ** (1 / 3)) ** 0.5, 'C': (q * p ** 0.5) ** (1 / 3),
             'D': (p * q ** 0.5) ** (1 / 3)}
    names = []
    while value:
        best = max(value, key=value.get)
        names.append(best)
        del value[best]
    return ''.join(names)
