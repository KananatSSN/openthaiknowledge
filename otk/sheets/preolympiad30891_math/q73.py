"""ข้อ 73 — (a) is one line written twice; (b) is two parallel lines, so both statements are right.

Second equation of (b): 4x − 6y = ``rhs``. The answer lists the correct statements.
``solve`` compares ratios; ``check`` counts lattice solutions."""

PARAMS = {'rhs': -10}
ANSWER = 'a, b'
VARIANTS = [{'rhs': 10}, {'rhs': 7}, {'rhs': 0}]


def solve(rhs=-10):
    first = 5 * -2 == -10                        # times −2 gives the second equation
    second = 5 * 2 != rhs                        # times 2 gives the same left side
    return ', '.join(k for k, t in (('a', first), ('b', second)) if t)


def check(rhs=-10):
    halves = [i / 6 for i in range(-120, 121)]

    def count(p, q, c, s, t, d):
        on_first = [(x, (c - p * x) / q) for x in halves]
        return sum(abs(s * x + t * y - d) < 1e-9 for x, y in on_first)

    first, second = count(-2, 3, 5, 4, -6, -10) > 1, count(2, -3, 5, 4, -6, rhs) == 0
    return ', '.join(k for k, t in (('a', first), ('b', second)) if t)
