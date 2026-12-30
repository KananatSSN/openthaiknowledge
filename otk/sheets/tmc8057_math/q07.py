"""ข้อ 7 — AB = [[−3, 4], [3, 6], [9, 8]], so d₁₂ = 13, d₂₃ = 0, d₃₁ = 16 and the sum is 29.

``check`` multiplies A by BC instead; b is the entry 2 of B."""
PARAMS = {'b': 2}
ANSWER = 29
VARIANTS = [{'b': 3}]


def solve(b=2):
    # rows of AB: (−5 + 2, 2b), (3, 3b), (5 + 4, 4b)
    return (9 + 2 * b) + (12 - 6 * b) + 8 * b


def check(b=2):
    A, B, C = [[1, 2], [0, 3], [-1, 4]], [[-5, 0], [1, b]], [[0, -3, 4], [2, 1, -2]]

    def mul(p, q):
        return [[sum(x * y for x, y in zip(r, c)) for c in zip(*q)] for r in p]
    D = mul(A, mul(B, C))
    return D[0][1] + D[1][2] + D[2][0]
