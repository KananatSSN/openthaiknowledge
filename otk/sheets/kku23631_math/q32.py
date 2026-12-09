"""ข้อ 32 — at x = 1: −3 = P(1)(−1) + 5, so P(1) = 8, the sum of P's coefficients (P = 2x³ + 3x² − x + 4).

The answer is P(1). ``solve`` substitutes x = 1; ``check`` divides by synthetic division."""

PARAMS = {'lhs': (2, -1, -6, 11, -9), 'r': (1, 5, -1)}
ANSWER = 8
VARIANTS = [{'r': (0, 7, -1)}, {'lhs': (2, -1, -6, 11, -5), 'r': (1, 5, 3)}, {'lhs': (1, 0, -6, 11, -14), 'r': (0, 0, 0)}]


def solve(lhs=(2, -1, -6, 11, -9), r=(1, 5, -1)):
    at1 = sum(lhs) - sum(r)
    return at1 // (1 - 2)


def check(lhs=(2, -1, -6, 11, -9), r=(1, 5, -1)):
    c = list(lhs)
    r3 = (0,) * (len(c) - len(r)) + tuple(r)
    c = [a - b for a, b in zip(c, r3)]
    q = [c[0]]
    for a in c[1:]:
        q.append(a + 2 * q[-1])
    return sum(q[:-1]) if q[-1] == 0 else None
