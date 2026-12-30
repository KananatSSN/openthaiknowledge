"""ข้อ 25 — 2a = 6 and a² + b + 1 = 12 give a = 3, b = 2, and the constant −ab + b = −4 fits: (a + b)/(a − b) = 5.

``check`` searches whole a and b that satisfy the division; the coefficients are the parameter."""
PARAMS = {'c': (-6, 12, -4)}
ANSWER = 5
VARIANTS = [{'c': (-8, 20, -9)}]


def solve(c=(-6, 12, -4)):
    a = -c[0] // 2
    b = c[1] - 1 - a * a
    assert b - a * b == c[2]
    return (a + b) / (a - b)


def check(c=(-6, 12, -4)):
    found = [(a + b) / (a - b) for a in range(-20, 21) for b in range(-20, 21) if a != b
             and all((x * x - a * x + b) * (x - a) + x + b == x ** 3 + c[0] * x * x + c[1] * x + c[2] for x in range(-3, 4))]
    assert len(found) == 1
    return found[0]
