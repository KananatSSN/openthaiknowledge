"""ข้อ 1.27 — 3/4 of A's 120 earn 15,000 or more (90), half of B's 80 earn under 22,000 (40): the difference is 50.

The answer is the difference for company sizes. ``check`` builds data sets with those quartiles and counts."""

PARAMS = {'nA': 120, 'nB': 80}
ANSWER = 50
VARIANTS = [{'nA': 200}, {'nB': 160}, {'nA': 40, 'nB': 120}]


def solve(nA=120, nB=80):
    return abs(nA * 3 // 4 - nB // 2)


def check(nA=120, nB=80):
    def data(n, q):
        k = n // 4
        out = []
        for a, b in zip(q, q[1:]):
            out += [a + (b - a) * (j + 0.5) / k for j in range(k)]
        return out
    A = data(nA, (12000, 15000, 20000, 25000, 40000))
    B = data(nB, (14000, 18000, 22000, 28000, 35000))
    return abs(sum(x >= 15000 for x in A) - sum(x < 22000 for x in B))
