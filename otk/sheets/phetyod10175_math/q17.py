"""ข้อ 17 — (50 + k)(p − 2k) is greatest at k = 40, so p = 260 baht; for 100 people 100 · 160 = 16000.

``check`` looks for the rate whose income is the same one person either side of the best number."""
PARAMS = {'best': 90}
ANSWER = 16000
VARIANTS = [{'best': 80}]


def solve(best=90):
    p = 2 * (best - 50) + 2 * best
    return 100 * (p - 2 * 50)


def check(best=90):
    def income(p, n):
        return n * (p - 2 * (n - 50))
    hits = [p for p in range(1, 1000) if income(p, best - 1) == income(p, best + 1) < income(p, best)]
    assert len(hits) == 1
    return income(hits[0], 100)
