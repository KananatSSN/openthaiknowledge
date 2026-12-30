"""ข้อ 16 — a + b + c = 0 makes a × b = b × c = c × a, and each term is the reverse of one of them: −3(a × b).

``check`` computes with vectors in space; last = 1 writes a × b as the third term. The answer is the factor of a × b."""
PARAMS = {'last': -1}
ANSWER = -3
VARIANTS = [{'last': 1}]


def solve(last=-1):
    return -2 + last


def check(last=-1):
    def cross(p, q):
        return p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]
    factors = set()
    for a, b in (((1, 2, 3), (0, -1, 4)), ((2, 0, -1), (5, 1, 1)), ((-3, 1, 2), (1, 1, 7))):
        c = tuple(-x - y for x, y in zip(a, b))
        total = [sum(v) for v in zip(cross(a, c), cross(c, b), cross(b, a) if last < 0 else cross(a, b))]
        base = cross(a, b)
        k = next(t / u for t, u in zip(total, base) if u)
        assert all(t == k * u for t, u in zip(total, base))
        factors.add(k)
    assert len(factors) == 1
    return factors.pop()
