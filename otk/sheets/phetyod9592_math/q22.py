"""ข้อ 22 — (1 − a)(1 − b)(1 − c) = P(1) = 2 and (1 + a)(1 + b)(1 + c) = −P(−1) = 4, so the product is 8.

No option has this value; the printed key marks 20. ``check`` expands in a² + b² + c², (ab)² + (bc)² + (ca)² and (abc)²."""
PARAMS = {'c': 3}
ANSWER = 8
VARIANTS = [{'c': 4}]


def solve(c=3):
    def P(x):
        return x ** 3 - 4 * x ** 2 + 2 * x + c
    return P(1) * -P(-1)


def check(c=3):
    e1, e2, e3 = 4, 2, -c
    return 1 - (e1 ** 2 - 2 * e2) + (e2 ** 2 - 2 * e1 * e3) - e3 ** 2
