"""ข้อ 27 — P = (x² + 1)(x + a), so b = 1 and c = a: ten polynomials.

``check`` puts x = i into every polynomial; n is the largest coefficient."""
PARAMS = {'n': 10}
ANSWER = 10
VARIANTS = [{'n': 7}]


def solve(n=10):
    return n


def check(n=10):
    # P(i) = (c − a) + (b − 1)i
    return sum(complex(0, 1) ** 3 + a * complex(0, 1) ** 2 + b * complex(0, 1) + c == 0
               for a in range(1, n + 1) for b in range(1, n + 1) for c in range(1, n + 1))
