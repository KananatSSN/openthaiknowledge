"""ข้อ 13 — whatever the digits, A − B × A ÷ B = A − A = 0 as long as B ≠ 0; here x's 2,570th digit is 1 and y's 2,571st is 9.

The answer is the value. ``solve`` divides long-hand; ``check`` reads each digit with modular powers."""

from fractions import Fraction

PARAMS = {'x': ((53, 66), (905, 999)), 'y': ((76467, 9990), (1, 3)), 'pa': 2570, 'pb': 2571}
ANSWER = 0
VARIANTS = [{'pa': 11}, {'pb': 8}, {'pa': 100, 'pb': 101}]
NOTE = 'The expression is read left to right: A − ((B × A) ÷ B).'


def solve(x=((53, 66), (905, 999)), y=((76467, 9990), (1, 3)), pa=2570, pb=2571):
    X = Fraction(*x[0]) + Fraction(*x[1])
    Y = Fraction(*y[0]) / Fraction(*y[1])
    def digit(q, k):
        r = q.numerator % q.denominator
        d = 0
        for _ in range(k):
            r *= 10
            d, r = divmod(r, q.denominator)
        return d
    A, B = digit(X, pa), digit(Y, pb)
    v = A - Fraction(B * A, B)
    return int(v)


def check(x=((53, 66), (905, 999)), y=((76467, 9990), (1, 3)), pa=2570, pb=2571):
    def digit(n, d, k):
        return 10 * (n * pow(10, k - 1, d) % d) // d
    nx = x[0][0] * x[1][1] + x[1][0] * x[0][1]
    dx = x[0][1] * x[1][1]
    ny, dy = y[0][0] * y[1][1], y[0][1] * y[1][0]
    A, B = digit(nx, dx, pa), digit(ny, dy, pb)
    assert B != 0
    return A - B * A // B
